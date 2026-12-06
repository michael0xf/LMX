# base:klib — method reference

Pinned source version: `snapshot 97a0fcb790b4`. License: MIT; LICENSE.txt and per-file notices retained.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_87da63c2c0b7a463"></a>
## `bgzf_check_EOF`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | BGZF file handler opened for reading |

```c
int bgzf_check_EOF ( BGZF * fp )
```

Check if the BGZF end-of-file (EOF) marker is present

**Result:** 1 if EOF is present; 0 if not or on I/O error

**Call shape:**

```lm2
seq\klib\bgzf_check_EOF(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:137](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L137) · [bgzf.h:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)


<a id="method-capi_f50ac6a22fbbccee"></a>
## `bgzf_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | BGZF file handler |

```c
int bgzf_close ( BGZF * fp )
```

Close the BGZF and free all associated resources.

**Result:** 0 on success and -1 on error

**Call shape:**

```lm2
seq\klib\bgzf_close(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L86) · [bgzf.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)


<a id="method-capi_485ef2424e2c4cf8"></a>
## `bgzf_dopen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `int` | file descriptor |
| `mode` | `const char *` | mode matching /[rwu0-9]+/: 'r' for reading, 'w' for writing and a digit specifies the zlib compression level; if both 'r' and 'w' are present, 'w' is ignored. |

```c
BGZF * bgzf_dopen ( int fd , const char * mode )
```

Open an existing file descriptor for reading or writing.

**Result:** BGZF file handler; 0 on error

**Call shape:**

```lm2
seq\klib\bgzf_dopen(fd := input_fd; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L69) · [bgzf.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)


<a id="method-capi_ebd7fe240f351982"></a>
## `bgzf_flush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | Parameter of the source C declaration. |

```c
int bgzf_flush ( BGZF * fp )
```

Write the data in the buffer to the file.

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\bgzf_flush(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:114](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L114) · [bgzf.h:117](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)


<a id="method-capi_56fe30f9a753d09e"></a>
## `bgzf_flush_try`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | Parameter of the source C declaration. |
| `size` | `ssize_t` | Parameter of the source C declaration. |

```c
int bgzf_flush_try ( BGZF * fp , ssize_t size )
```

Flush the file if the remaining buffer size is smaller than _size_

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\bgzf_flush_try(fp := input_fp; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:165](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L165) · [bgzf.h:168](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)


<a id="method-capi_81ab0deea6128d3d"></a>
## `bgzf_getc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | BGZF file handler |

```c
int bgzf_getc ( BGZF * fp )
```

Read one byte from a BGZF file. It is faster than bgzf_read()

**Result:** byte read; -1 on end-of-file or error

**Call shape:**

```lm2
seq\klib\bgzf_getc(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L170) · [bgzf.h:175](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)


<a id="method-capi_349a1e80170a7bc3"></a>
## `bgzf_getline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | BGZF file handler |
| `delim` | `int` | delimitor |
| `str` | `kstring_t *` | string to write to; must be initialized |

```c
int bgzf_getline ( BGZF * fp , int delim , kstring_t * str )
```

Read one line from a BGZF file. It is faster than bgzf_getc()

**Result:** length of the string; 0 on end-of-file; negative on error

**Call shape:**

```lm2
seq\klib\bgzf_getline(fp := input_fp; delim := input_delim; str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:177](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L177) · [bgzf.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)


<a id="method-capi_95c28d4ddeed065c"></a>
## `bgzf_is_bgzf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `const char *` | file name |

```c
int bgzf_is_bgzf ( const char * fn )
```

Check if a file is in the BGZF format

**Result:** 1 if _fn_ is BGZF; 0 if not or on I/O error

**Call shape:**

```lm2
seq\klib\bgzf_is_bgzf(fn := input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:145](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L145) · [bgzf.h:151](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)


<a id="method-capi_d8853ded5ecc1cf0"></a>
## `bgzf_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `mode` | `const char *` | Parameter of the source C declaration. |

```c
BGZF * bgzf_open ( const char * path , const char * mode )
```

Open the specified file for reading or writing.

**Native result:** `BGZF *`.

**Call shape:**

```lm2
seq\klib\bgzf_open(path := input_path; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L81) · [bgzf.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)


<a id="method-capi_82e5a7ae726769ca"></a>
## `bgzf_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | BGZF file handler |
| `data` | `void *` | data array to read into |
| `length` | `ssize_t` | size of data to read |

```c
ssize_t bgzf_read ( BGZF * fp , void * data , ssize_t length )
```

Read up to _length_ bytes from the file storing into _data_.

**Result:** number of bytes actually read; 0 on end-of-file and -1 on error

**Call shape:**

```lm2
seq\klib\bgzf_read(fp := input_fp; data := input_data; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:94](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L94) · [bgzf.h:102](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)


<a id="method-capi_787f4bf5c702b0f4"></a>
## `bgzf_read_block`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | Parameter of the source C declaration. |

```c
int bgzf_read_block ( BGZF * fp )
```

Read the next BGZF block.

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\bgzf_read_block(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:187](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L187) · [bgzf.h:190](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)


<a id="method-capi_193863d0615ac20f"></a>
## `bgzf_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | BGZF file handler |
| `pos` | `int64_t` | virtual file offset returned by bgzf_tell() |
| `whence` | `int` | must be SEEK_SET |

```c
int64_t bgzf_seek ( BGZF * fp , int64_t pos , int whence )
```

Set the file to read from the location specified by _pos_.

**Result:** 0 on success and -1 on error

**Call shape:**

```lm2
seq\klib\bgzf_seek(fp := input_fp; pos := input_pos; whence := input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:127](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L127) · [bgzf.h:135](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)


<a id="method-capi_c133e6ae9c5c5404"></a>
## `bgzf_set_cache_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | BGZF file handler |
| `size` | `int` | size of cache in bytes; 0 to disable caching (default) |

```c
void bgzf_set_cache_size ( BGZF * fp , int size )
```

Set the cache size. Only effective when compiled with -DBGZF_CACHE.

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\bgzf_set_cache_size(fp := input_fp; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:157](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L157) · [bgzf.h:163](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)


<a id="method-capi_bbe2962e08dbdaca"></a>
## `bgzf_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `BGZF *` | BGZF file handler |
| `data` | `const void *` | data array to write |
| `length` | `ssize_t` | size of data to write |

```c
ssize_t bgzf_write ( BGZF * fp , const void * data , ssize_t length )
```

Write _length_ bytes from _data_ to the file.

**Result:** number of bytes actually written; -1 on error

**Call shape:**

```lm2
seq\klib\bgzf_write(fp := input_fp; data := input_data; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bgzf.h:104](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L104) · [bgzf.h:112](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)


<a id="method-capi_97684286baa2bfe7"></a>
## `calloc2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_row` | `int` | Parameter of the source C declaration. |
| `n_col` | `int` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |

```c
static inline void * * calloc2 ( int n_row , int n_col , int size )
```

**Native result:** `void * *`.

**Call shape:**

```lm2
seq\klib\calloc2(n_row := input_n_row; n_col := input_n_col; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.h:97](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38d28ecff2186262"></a>
## `hmm_Q`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `he` | `const hmm_exp_t *` | Parameter of the source C declaration. |

```c
FLOAT hmm_Q ( const hmm_par_t * hp , const hmm_exp_t * he )
```

the Q function that should be maximized in EM

the EM-Q function

**Native result:** `FLOAT`.

**Call shape:**

```lm2
seq\klib\hmm_Q(hp := input_hp; he := input_he)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:361](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L361) · [khmm.h:88](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L88) · [khmm.h:89](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L89)


<a id="method-capi_8ab9b8dd7b27c47c"></a>
## `hmm_Q0`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `he` | `hmm_exp_t *` | Parameter of the source C declaration. |

```c
FLOAT hmm_Q0 ( const hmm_par_t * hp , hmm_exp_t * he )
```

**Native result:** `FLOAT`.

**Call shape:**

```lm2
seq\klib\hmm_Q0(hp := input_hp; he := input_he)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d0108a8a1c8b39a"></a>
## `hmm_Viterbi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `hd` | `hmm_data_t *` | Parameter of the source C declaration. |

```c
FLOAT hmm_Viterbi ( const hmm_par_t * hp , hmm_data_t * hd )
```

Viterbi, forward and backward algorithms

Viterbi algorithm

**Native result:** `FLOAT`.

**Call shape:**

```lm2
seq\klib\hmm_Viterbi(hp := input_hp; hd := input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L81) · [khmm.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L73) · [khmm.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L74)


<a id="method-capi_cdb1f0d3d77383c2"></a>
## `hmm_add_expect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `he0` | `const hmm_exp_t *` | Parameter of the source C declaration. |
| `he1` | `hmm_exp_t *` | Parameter of the source C declaration. |

```c
void hmm_add_expect ( const hmm_exp_t * he0 , hmm_exp_t * he1 )
```

add he0 counts to he1 counts

add he0 to he1

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\hmm_add_expect(he0 := input_he0; he1 := input_he1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:344](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L344) · [khmm.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L86) · [khmm.h:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L87)


<a id="method-capi_0606e983e49f42ba"></a>
## `hmm_backward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `hd` | `hmm_data_t *` | Parameter of the source C declaration. |

```c
void hmm_backward ( const hmm_par_t * hp , hmm_data_t * hd )
```

backward algorithm

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\hmm_backward(hp := input_hp; hd := input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:208](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L208) · [khmm.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)


<a id="method-capi_a34e58252f35fa8b"></a>
## `hmm_delete_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hd` | `hmm_data_t *` | Parameter of the source C declaration. |

```c
void hmm_delete_data ( hmm_data_t * hd )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\hmm_delete_data(hd := input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4ecf8377bdac2a5"></a>
## `hmm_delete_exp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `he` | `hmm_exp_t *` | Parameter of the source C declaration. |

```c
void hmm_delete_exp ( hmm_exp_t * he )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\hmm_delete_exp(he := input_he)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7fcbac7ebdf22e16"></a>
## `hmm_delete_par`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `hmm_par_t *` | Parameter of the source C declaration. |

```c
void hmm_delete_par ( hmm_par_t * hp )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\hmm_delete_par(hp := input_hp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.h:66](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52e3a753c87ca7f4"></a>
## `hmm_expect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `hd` | `const hmm_data_t *` | Parameter of the source C declaration. |

```c
hmm_exp_t * hmm_expect ( const hmm_par_t * hp , const hmm_data_t * hd )
```

expected counts of transitions and emissions

expected counts

**Native result:** `hmm_exp_t *`.

**Call shape:**

```lm2
seq\klib\hmm_expect(hp := input_hp; hd := input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:295](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L295) · [khmm.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L84) · [khmm.h:85](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L85)


<a id="method-capi_8389c1ec5280e5e2"></a>
## `hmm_forward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `hd` | `hmm_data_t *` | Parameter of the source C declaration. |

```c
void hmm_forward ( const hmm_par_t * hp , hmm_data_t * hd )
```

forward algorithm

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\hmm_forward(hp := input_hp; hd := input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L143) · [khmm.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)


<a id="method-capi_f29b7270c41e4a0e"></a>
## `hmm_lk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hd` | `const hmm_data_t *` | Parameter of the source C declaration. |

```c
FLOAT hmm_lk ( const hmm_data_t * hd )
```

log-likelihood of the observations (natural based)

log-likelihood of the observation

**Native result:** `FLOAT`.

**Call shape:**

```lm2
seq\klib\hmm_lk(hd := input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:243](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L243) · [khmm.h:78](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L78) · [khmm.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L79)


<a id="method-capi_56c17ecfddd8f7d6"></a>
## `hmm_new_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `L` | `int` | Parameter of the source C declaration. |
| `seq` | `const char *` | Parameter of the source C declaration. |
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |

```c
hmm_data_t * hmm_new_data ( int L , const char * seq , const hmm_par_t * hp )
```

initialize and destroy hmm_data_t

new/delete hmm_data_t

**Native result:** `hmm_data_t *`.

**Call shape:**

```lm2
seq\klib\hmm_new_data(L := input_L; seq := input_seq; hp := input_hp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L35) · [khmm.h:67](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L67) · [khmm.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L68)


<a id="method-capi_eef47ff45daf158f"></a>
## `hmm_new_exp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |

```c
hmm_exp_t * hmm_new_exp ( const hmm_par_t * hp )
```

initialize and destroy hmm_exp_t

new/delete hmm_exp_t

**Native result:** `hmm_exp_t *`.

**Call shape:**

```lm2
seq\klib\hmm_new_exp(hp := input_hp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L58) · [khmm.h:70](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L70) · [khmm.h:71](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L71)


<a id="method-capi_146269dc5da7c7de"></a>
## `hmm_new_par`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |

```c
hmm_par_t * hmm_new_par ( int m , int n )
```

initialize and destroy hmm_par_t

new/delete hmm_par_t

**Native result:** `hmm_par_t *`.

**Call shape:**

```lm2
seq\klib\hmm_new_par(m := input_m; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L8) · [khmm.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L64) · [khmm.h:65](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L65)


<a id="method-capi_896d6db68f4a1387"></a>
## `hmm_post_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `hd` | `hmm_data_t *` | Parameter of the source C declaration. |

```c
void hmm_post_decode ( const hmm_par_t * hp , hmm_data_t * hd )
```

posterior decoding

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\hmm_post_decode(hp := input_hp; hd := input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:262](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L262) · [khmm.h:82](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L82) · [khmm.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L83)


<a id="method-capi_d49a601b24731755"></a>
## `hmm_post_state`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `hd` | `const hmm_data_t *` | Parameter of the source C declaration. |
| `u` | `int` | Parameter of the source C declaration. |
| `prob` | `FLOAT *` | Parameter of the source C declaration. |

```c
FLOAT hmm_post_state ( const hmm_par_t * hp , const hmm_data_t * hd , int u , FLOAT * prob )
```

posterior probability at the position on the sequence

posterior probability of states

**Native result:** `FLOAT`.

**Call shape:**

```lm2
seq\klib\hmm_post_state(hp := input_hp; hd := input_hd; u := input_u; prob := input_prob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:284](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L284) · [khmm.h:80](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L80) · [khmm.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L81)


<a id="method-capi_4fb2bac07983c619"></a>
## `hmm_pre_backward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `hmm_par_t *` | Parameter of the source C declaration. |

```c
void hmm_pre_backward ( hmm_par_t * hp )
```

precalculate hp->ae

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\hmm_pre_backward(hp := input_hp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:192](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L192) · [khmm.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)


<a id="method-capi_d936d36d9ec5b7c2"></a>
## `hmm_simulate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hp` | `const hmm_par_t *` | Parameter of the source C declaration. |
| `L` | `int` | Parameter of the source C declaration. |

```c
char * hmm_simulate ( const hmm_par_t * hp , int L )
```

simulate sequences

simulate sequence

**Native result:** `char *`.

**Call shape:**

```lm2
seq\klib\hmm_simulate(hp := input_hp; L := input_L)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khmm.c:384](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L384) · [khmm.h:91](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L91) · [khmm.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L92)


<a id="method-capi_2b30ff58570fae00"></a>
## `kba_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kba` | `void *` | Parameter of the source C declaration. |
| `len` | `unsigned` | size of the memory to allocate |
| `aln` | `unsigned` | alignment; must be power of 2 |

```c
void * kba_alloc ( void * kba , unsigned len , unsigned aln )
```

Allocate memory from a blocked arena

**Result:** pointer to the memory on success; NULL on insufficient memory or
when len is longer than block length

**Call shape:**

```lm2
seq\klib\kba_alloc(kba := input_kba; len := input_len; aln := input_aln)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kbarena.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L22) · [kbarena.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L31)


<a id="method-capi_f6d2f072a45130d1"></a>
## `kba_capacity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ba_` | `const void *` | Parameter of the source C declaration. |

```c
size_t kba_capacity ( const void * ba_ )
```

Get the capacity in byte

**Native result:** `size_t`.

**Call shape:**

```lm2
seq\klib\kba_capacity(ba_ := input_ba_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kbarena.h:39](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L39) · [kbarena.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L40)


<a id="method-capi_7618572d6b658ce5"></a>
## `kba_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kba` | `void *` | Parameter of the source C declaration. |

```c
void kba_destroy ( void * kba )
```

Destroy a blocked arena

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kba_destroy(kba := input_kba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kbarena.h:19](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L19) · [kbarena.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L20)


<a id="method-capi_bd8c66105a13329d"></a>
## `kba_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `blen` | `unsigned` | block length in bytes |

```c
void * kba_init ( unsigned blen )
```

Initialize a blocked arena

**Result:** pointer to a blocked arena

**Call shape:**

```lm2
seq\klib\kba_init(blen := input_blen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kbarena.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L10) · [kbarena.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L17)


<a id="method-capi_45db50e4dcaf93f8"></a>
## `kba_restore`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kba` | `void *` | Parameter of the source C declaration. |

```c
int kba_restore ( void * kba )
```

Restore the state (effectively free all memory allocated after the pairing save)

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kba_restore(kba := input_kba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kbarena.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L36) · [kbarena.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L37)


<a id="method-capi_ef03f2a5b75c09d2"></a>
## `kba_save`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kba` | `void *` | Parameter of the source C declaration. |

```c
int kba_save ( void * kba )
```

Save the state

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kba_save(kba := input_kba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kbarena.h:33](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L33) · [kbarena.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L34)


<a id="method-capi_7df32c931ac1efdd"></a>
## `kbi_DNAcount64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `y` | `uint64_t` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |

```c
static inline uint64_t kbi_DNAcount64 ( uint64_t y , int c )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
seq\klib\kbi_DNAcount64(y := input_y; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kbit.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4d0dbe3a1b44fd8"></a>
## `kbi_popcount64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `y` | `uint64_t` | Parameter of the source C declaration. |

```c
static inline uint64_t kbi_popcount64 ( uint64_t y )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
seq\klib\kbi_popcount64(y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kbit.h:6](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L6)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6bfaf7ab6ec12b22"></a>
## `kcalloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `km` | `void *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * kcalloc ( void * km , size_t count , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\kcalloc(km := input_km; count := input_count; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ed11dd71058eaf8"></a>
## `kclose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `void *` | Parameter of the source C declaration. |

```c
int kclose ( void * handle )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kclose(handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kopen.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb652c4c124466ac"></a>
## `ke_core_sstq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | dimension |
| `b` | `double *` | diagonal and eigenvalues on return ([n]; in & out) |
| `c` | `double *` | subdiagonal ([n]; in) |
| `q` | `double *` | transformation matrix and eigenvectors on return ([n*n]; in & out) |
| `cal_ev` | `int` | compute eigenvectors or not (faster without vectors) |
| `eps` | `double` | precision |
| `l` | `int` | max iterations |

```c
int ke_core_sstq ( int n , double * b , double * c , double * q , int cal_ev , double eps , int l )
```

Compute eigenvalues and eigenvectors for a tridiagonal matrix

**Result:** 0 on success; KE_EXCESS_ITER if too many iterations

**Call shape:**

```lm2
seq\klib\ke_core_sstq(n := input_n; b := input_b; c := input_c; q := input_q; cal_ev := input_cal_ev; eps := input_eps; l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [keigen.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L34) · [keigen.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L47)


<a id="method-capi_151dd692a6911762"></a>
## `ke_core_strq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | dimension |
| `q` | `double *` | input matrix and transformation matrix ([n*n]; in & out) |
| `b` | `double *` | diagonal ([n]; out) |
| `c` | `double *` | subdiagonal ([n]; out) |

```c
void ke_core_strq ( int n , double * q , double * b , double * c )
```

Transform a real symmetric matrix to a tridiagonal matrix

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\ke_core_strq(n := input_n; q := input_q; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [keigen.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L24) · [keigen.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L32)


<a id="method-capi_7a7904e9de8bd086"></a>
## `ke_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `kexpr_t *` | Parameter of the source C declaration. |

```c
void ke_destroy ( kexpr_t * ke )
```

free memory allocated during parsing

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\ke_destroy(ke := input_ke)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L34) · [kexpr.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L35)


<a id="method-capi_dfbe229775c63c57"></a>
## `ke_eigen_sd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | dimension |
| `a` | `double *` | input matrix and eigenvalues on return ([n*n]; in & out) |
| `v` | `double *` | eigenvalues ([n]; out) |
| `cal_ev` | `int` | compute eigenvectos or not (faster without vectors) |
| `eps` | `double` | precision (<=0 for default) |
| `max_iter` | `int` | Parameter of the source C declaration. |

```c
int ke_eigen_sd ( int n , double * a , double * v , int cal_ev , double eps , int max_iter )
```

Compute eigenvalues/vectors for a dense symmetric matrix

**Result:** 0 on success; KE_EXCESS_ITER if too many iterations

**Call shape:**

```lm2
seq\klib\ke_eigen_sd(n := input_n; a := input_a; v := input_v; cal_ev := input_cal_ev; eps := input_eps; max_iter := input_max_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [keigen.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L10) · [keigen.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L22)


<a id="method-capi_54aa953f83028ec5"></a>
## `ke_eval`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `const kexpr_t *` | Parameter of the source C declaration. |
| `_i` | `int64_t *` | Parameter of the source C declaration. |
| `_r` | `double *` | Parameter of the source C declaration. |
| `_s` | `const char * *` | Parameter of the source C declaration. |
| `ret_type` | `int *` | Parameter of the source C declaration. |

```c
int ke_eval ( const kexpr_t * ke , int64_t * _i , double * _r , const char * * _s , int * ret_type )
```

evaluate expression; return error code; final value is returned via pointers

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ke_eval(ke := input_ke; _i := input__i; _r := input__r; _s := input__s; ret_type := input_ret_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L56) · [kexpr.h:57](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L57)


<a id="method-capi_204bff263cf8d2cf"></a>
## `ke_eval_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `const kexpr_t *` | Parameter of the source C declaration. |
| `err` | `int *` | Parameter of the source C declaration. |

```c
int64_t ke_eval_int ( const kexpr_t * ke , int * err )
```

**Native result:** `int64_t`.

**Call shape:**

```lm2
seq\klib\ke_eval_int(ke := input_ke; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4c2774230082fc6"></a>
## `ke_eval_real`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `const kexpr_t *` | Parameter of the source C declaration. |
| `err` | `int *` | Parameter of the source C declaration. |

```c
double ke_eval_real ( const kexpr_t * ke , int * err )
```

**Native result:** `double`.

**Call shape:**

```lm2
seq\klib\ke_eval_real(ke := input_ke; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:59](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fad7a63f20eb6de0"></a>
## `ke_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `_s` | `const char *` | Parameter of the source C declaration. |
| `err` | `int *` | Parameter of the source C declaration. |

```c
kexpr_t * ke_parse ( const char * _s , int * err )
```

parse an expression and return errors in $err

**Native result:** `kexpr_t *`.

**Call shape:**

```lm2
seq\klib\ke_parse(_s := input__s; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L31) · [kexpr.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L32)


<a id="method-capi_3315d02ab00bf953"></a>
## `ke_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `const kexpr_t *` | Parameter of the source C declaration. |

```c
void ke_print ( const kexpr_t * ke )
```

print the expression in Reverse Polish notation (RPN)

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\ke_print(ke := input_ke)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:61](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L61) · [kexpr.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L62)


<a id="method-capi_c079b72b7b7175ba"></a>
## `ke_set_default_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `kexpr_t *` | Parameter of the source C declaration. |

```c
int ke_set_default_func ( kexpr_t * ke )
```

set default math functions

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ke_set_default_func(ke := input_ke)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:50](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L50) · [kexpr.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L51)


<a id="method-capi_c7f2bd29dd19f81a"></a>
## `ke_set_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `kexpr_t *` | Parameter of the source C declaration. |
| `var` | `const char *` | Parameter of the source C declaration. |
| `x` | `int64_t` | Parameter of the source C declaration. |

```c
int ke_set_int ( kexpr_t * ke , const char * var , int64_t x )
```

set a variable to integer value and return the occurrence of the variable

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ke_set_int(ke := input_ke; var := input_var; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L37) · [kexpr.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L38)


<a id="method-capi_2152d7fcafceb936"></a>
## `ke_set_real`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `kexpr_t *` | Parameter of the source C declaration. |
| `var` | `const char *` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
int ke_set_real ( kexpr_t * ke , const char * var , double x )
```

set a variable to real value and return the occurrence of the variable

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ke_set_real(ke := input_ke; var := input_var; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L40) · [kexpr.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L41)


<a id="method-capi_d01f5fe0eed0132d"></a>
## `ke_set_real_func1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `kexpr_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `func` | `double ( * ) ( double )` | Parameter of the source C declaration. |

```c
int ke_set_real_func1 ( kexpr_t * ke , const char * name , double ( * func ) ( double ) )
```

set a user-defined function

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ke_set_real_func1(ke := input_ke; name := input_name; func := input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L46) · [kexpr.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L47)


<a id="method-capi_17fe4aa4dcc1f7e2"></a>
## `ke_set_real_func2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `kexpr_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `func` | `double ( * ) ( double , double )` | Parameter of the source C declaration. |

```c
int ke_set_real_func2 ( kexpr_t * ke , const char * name , double ( * func ) ( double , double ) )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ke_set_real_func2(ke := input_ke; name := input_name; func := input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2801ef6b87b2af61"></a>
## `ke_set_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ke` | `kexpr_t *` | Parameter of the source C declaration. |
| `var` | `const char *` | Parameter of the source C declaration. |
| `x` | `const char *` | Parameter of the source C declaration. |

```c
int ke_set_str ( kexpr_t * ke , const char * var , const char * x )
```

set a variable to string value and return the occurrence of the variable

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ke_set_str(ke := input_ke; var := input_var; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:43](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L43) · [kexpr.h:44](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L44)


<a id="method-capi_02e4f818aba28355"></a>
## `ke_unset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e` | `kexpr_t *` | Parameter of the source C declaration. |

```c
void ke_unset ( kexpr_t * e )
```

mark all variable as unset

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\ke_unset(e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kexpr.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L53) · [kexpr.h:54](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L54)


<a id="method-capi_267113ae0eade2bf"></a>
## `ketopt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `ketopt_t *` | status; shall be initialized to KETOPT_INIT on the first call |
| `argc` | `int` | length of argv[] |
| `argv` | `char * [ ]` | list of command-line arguments; argv[0] is ignored |
| `permute` | `int` | non-zero to move options ahead of non-option arguments |
| `ostr` | `const char *` | option string |
| `longopts` | `const ko_longopt_t *` | long options |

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

**Call shape:**

```lm2
seq\klib\ketopt(s := input_s; argc := input_argc; argv := input_argv; permute := input_permute; ostr := input_ostr; longopts := input_longopts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ketopt.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L36) · [ketopt.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L56)


<a id="method-capi_164756a04184d721"></a>
## `ketopt_permute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `argv` | `char * [ ]` | Parameter of the source C declaration. |
| `j` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |

```c
static void ketopt_permute ( char * argv [ ] , int j , int n )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\ketopt_permute(argv := input_argv; j := input_j; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ketopt.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_066063310a7efb8e"></a>
## `kf_betai`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |

```c
double kf_betai ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape:**

```lm2
seq\klib\kf_betai(a := input_a; b := input_b; x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmath.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d8797c65cb29796"></a>
## `kf_erfc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
seq\klib\kf_erfc(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmath.c:283](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L283) · [kmath.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L29)


<a id="method-capi_488079c8de741d53"></a>
## `kf_gammap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `double` | Parameter of the source C declaration. |
| `z` | `double` | Parameter of the source C declaration. |

```c
double kf_gammap ( double s , double z )
```

**Native result:** `double`.

**Call shape:**

```lm2
seq\klib\kf_gammap(s := input_s; z := input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmath.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1292d6a1fe0b9bfc"></a>
## `kf_gammaq`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `double` | Parameter of the source C declaration. |
| `z` | `double` | Parameter of the source C declaration. |

```c
double kf_gammaq ( double s , double z )
```

**Native result:** `double`.

**Call shape:**

```lm2
seq\klib\kf_gammaq(s := input_s; z := input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmath.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f822c21eb8a00132"></a>
## `kf_lgamma`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `z` | `double` | Parameter of the source C declaration. |

```c
double kf_lgamma ( double z )
```

****************** Special functions * *******************

Log gamma function
{\Gamma(z)}
AS245, 2nd algorithm, http://lib.stat.cmu.edu/apstat/245

**Native result:** `double`.

**Call shape:**

```lm2
seq\klib\kf_lgamma(z := input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmath.c:264](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L264) · [kmath.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L24) · [kmath.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L28)


<a id="method-capi_4c0805b572634c48"></a>
## `kfree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `km` | `void *` | Parameter of the source C declaration. |
| `ptr` | `void *` | Parameter of the source C declaration. |

```c
void kfree ( void * km , void * ptr )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kfree(km := input_km; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:18](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dbe88944f6deb6a0"></a>
## `kgetline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kstring_t *` | Parameter of the source C declaration. |
| `fgets` | `kgets_func *` | Parameter of the source C declaration. |
| `fp` | `void *` | Parameter of the source C declaration. |

```c
int kgetline ( kstring_t * s , kgets_func * fgets , void * fp )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kgetline(s := input_s; fgets := input_fgets; fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c84aa7525d610f03"></a>
## `kh_hash_bytes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `len` | `int` | Parameter of the source C declaration. |
| `s` | `const unsigned char *` | Parameter of the source C declaration. |

```c
static kh_inline khint_t kh_hash_bytes ( int len , const unsigned char * s )
```

**Native result:** `kh_inline khint_t`.

**Call shape:**

```lm2
seq\klib\kh_hash_bytes(len := input_len; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khashl.h:474](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L474)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb4d44cf84051e59"></a>
## `kh_hash_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kh_cstr_t` | Parameter of the source C declaration. |

```c
static kh_inline khint_t kh_hash_str ( kh_cstr_t s )
```

**Native result:** `kh_inline khint_t`.

**Call shape:**

```lm2
seq\klib\kh_hash_str(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khashl.h:466](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L466)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_595e61d227a3a7d0"></a>
## `kh_hash_uint32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `khint_t` | Parameter of the source C declaration. |

```c
static kh_inline khint_t kh_hash_uint32 ( khint_t x )
```

*********************************** Common hash and equality functions * ************************************

**Native result:** `kh_inline khint_t`.

**Call shape:**

```lm2
seq\klib\kh_hash_uint32(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khashl.h:440](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L440) · [khashl.h:448](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L448)


<a id="method-capi_59fb101745a9a391"></a>
## `kh_hash_uint64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `khint64_t` | Parameter of the source C declaration. |

```c
static kh_inline khint_t kh_hash_uint64 ( khint64_t x )
```

**Native result:** `kh_inline khint_t`.

**Call shape:**

```lm2
seq\klib\kh_hash_uint64(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [khashl.h:457](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L457)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c112a6e25587cc7"></a>
## `km_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `km` | `void *` | Parameter of the source C declaration. |

```c
void km_destroy ( void * km )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\km_destroy(km := input_km)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7848bf20e3dea50"></a>
## `km_init`

### Arguments

No arguments.

```c
void * km_init ( void )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\km_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [kalloc.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dbf9d7c0252d5a23"></a>
## `km_init2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `km_par` | `void *` | Parameter of the source C declaration. |
| `min_core_size` | `size_t` | Parameter of the source C declaration. |

```c
void * km_init2 ( void * km_par , size_t min_core_size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\km_init2(km_par := input_km_par; min_core_size := input_min_core_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5690b54fd4babcc9"></a>
## `km_stat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `_km` | `const void *` | Parameter of the source C declaration. |
| `s` | `km_stat_t *` | Parameter of the source C declaration. |

```c
void km_stat ( const void * _km , km_stat_t * s )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\km_stat(_km := input__km; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:23](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dd29116e31cbe03"></a>
## `km_stat_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `km` | `const void *` | Parameter of the source C declaration. |

```c
void km_stat_print ( const void * km )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\km_stat_print(km := input_km)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8a4ee7ef195d3fc"></a>
## `kmalloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `km` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * kmalloc ( void * km , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\kmalloc(km := input_km; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:14](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e467b574fbbaef6"></a>
## `kmemmem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `_str` | `const void *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `_pat` | `const void *` | Parameter of the source C declaration. |
| `m` | `int` | Parameter of the source C declaration. |
| `_prep` | `int * *` | Parameter of the source C declaration. |

```c
void * kmemmem ( const void * _str , int n , const void * _pat , int m , int * * _prep )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\kmemmem(_str := input__str; n := input_n; _pat := input__pat; m := input_m; _prep := input__prep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_457bab0de5be9faa"></a>
## `kmin_brent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `kmin1_f` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `tol` | `double` | Parameter of the source C declaration. |
| `xmin` | `double *` | Parameter of the source C declaration. |

```c
double kmin_brent ( kmin1_f func , double a , double b , void * data , double tol , double * xmin )
```

I copied this function somewhere several years ago with some of my modifications, but I forgot the source.

**Native result:** `double`.

**Call shape:**

```lm2
seq\klib\kmin_brent(func := input_func; a := input_a; b := input_b; data := input_data; tol := input_tol; xmin := input_xmin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmath.c:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L87) · [kmath.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L22)


<a id="method-capi_733be385083c2ea9"></a>
## `kmin_hj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `kmin_f` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `x` | `double *` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `r` | `double` | Parameter of the source C declaration. |
| `eps` | `double` | Parameter of the source C declaration. |
| `max_calls` | `int` | Parameter of the source C declaration. |

```c
double kmin_hj ( kmin_f func , int n , double * x , void * data , double r , double eps , int max_calls )
```

**Native result:** `double`.

**Call shape:**

```lm2
seq\klib\kmin_hj(func := input_func; n := input_n; x := input_x; data := input_data; r := input_r; eps := input_eps; max_calls := input_max_calls)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmath.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6443aff1768f9e84"></a>
## `kmp_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mp` | `void *` | Parameter of the source C declaration. |

```c
void * kmp_alloc ( void * mp )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\kmp_alloc(mp := input_mp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmempool.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L10)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e8c7a248698c2b49"></a>
## `kmp_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mp` | `void *` | Parameter of the source C declaration. |

```c
void kmp_destroy ( void * mp )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kmp_destroy(mp := input_mp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmempool.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L9)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e12d0dc607dc2dd2"></a>
## `kmp_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mp` | `void *` | Parameter of the source C declaration. |
| `p` | `void *` | Parameter of the source C declaration. |

```c
void kmp_free ( void * mp , void * p )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kmp_free(mp := input_mp; p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmempool.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L11)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac11ad4c97cc8455"></a>
## `kmp_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sz` | `unsigned` | Parameter of the source C declaration. |

```c
void * kmp_init ( unsigned sz )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\kmp_init(sz := input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kmempool.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60b0e8fef4bd3302"></a>
## `kn_format`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `node` | `const knhx1_t *` | Parameter of the source C declaration. |
| `root` | `int` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
void kn_format ( const knhx1_t * node , int root , kstring_t * s )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kn_format(node := input_node; root := input_root; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knhx.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_69f6d1e03ed29dc4"></a>
## `kn_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nhx` | `const char *` | Parameter of the source C declaration. |
| `_n` | `int *` | Parameter of the source C declaration. |
| `_error` | `int *` | Parameter of the source C declaration. |

```c
knhx1_t * kn_parse ( const char * nhx , int * _n , int * _error )
```

**Native result:** `knhx1_t *`.

**Call shape:**

```lm2
seq\klib\kn_parse(nhx := input_nhx; _n := input__n; _error := input__error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knhx.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebfedf6fb5774ca8"></a>
## `knet_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `knetFile *` | Parameter of the source C declaration. |

```c
int knet_close ( knetFile * fp )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\knet_close(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knetfile.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70284ead63756455"></a>
## `knet_dopen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `int` | Parameter of the source C declaration. |
| `mode` | `const char *` | Parameter of the source C declaration. |

```c
knetFile * knet_dopen ( int fd , const char * mode )
```

This only works with local files.

**Native result:** `knetFile *`.

**Call shape:**

```lm2
seq\klib\knet_dopen(fd := input_fd; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knetfile.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L53) · [knetfile.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L56)


<a id="method-capi_9f83cf5ffdc79db7"></a>
## `knet_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fn` | `const char *` | Parameter of the source C declaration. |
| `mode` | `const char *` | Parameter of the source C declaration. |

```c
knetFile * knet_open ( const char * fn , const char * mode )
```

***************** Generic routines * ******************

**Native result:** `knetFile *`.

**Call shape:**

```lm2
seq\klib\knet_open(fn := input_fn; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knetfile.c:447](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.c#L447) · [knetfile.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L51)


<a id="method-capi_1b4b6a2b89a8d2b4"></a>
## `knet_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `knetFile *` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `len` | `off_t` | Parameter of the source C declaration. |

```c
off_t knet_read ( knetFile * fp , void * buf , off_t len )
```

If ->is_ready==0, this routine updates ->fd; otherwise, it simply reads from ->fd.

**Native result:** `off_t`.

**Call shape:**

```lm2
seq\klib\knet_read(fp := input_fp; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knetfile.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L58) · [knetfile.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L62)


<a id="method-capi_ff18aab6c6890b92"></a>
## `knet_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `knetFile *` | Parameter of the source C declaration. |
| `off` | `int64_t` | Parameter of the source C declaration. |
| `whence` | `int` | Parameter of the source C declaration. |

```c
off_t knet_seek ( knetFile * fp , int64_t off , int whence )
```

This routine only sets ->offset and ->is_ready=0. It does not communicate with the FTP server.

**Native result:** `off_t`.

**Call shape:**

```lm2
seq\klib\knet_seek(fp := input_fp; off := input_off; whence := input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knetfile.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L64) · [knetfile.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L68)


<a id="method-capi_d2635788711bcae8"></a>
## `knet_win32_destroy`

### Arguments

The C declaration does not specify an argument prototype.

```c
void knet_win32_destroy ( )
```

**Native result:** `void`.

**Call form:** C99 f() does not establish the argument contract

Source: [knetfile.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55800a160677fdd8"></a>
## `knet_win32_init`

### Arguments

The C declaration does not specify an argument prototype.

```c
int knet_win32_init ( )
```

**Native result:** `int`.

**Call form:** C99 f() does not establish the argument contract

Source: [knetfile.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b130bd833d3b248"></a>
## `kopen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `fd` | `int *` | Parameter of the source C declaration. |

```c
void * kopen ( const char * filename , int * fd )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\kopen(filename := input_filename; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kopen.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L7)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6de02f8cf9193cdb"></a>
## `kputc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `int` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline int kputc ( int c , kstring_t * s )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kputc(c := input_c; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:154](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L154)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07c4cc335c91daa5"></a>
## `kputc_`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `int` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline int kputc_ ( int c , kstring_t * s )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kputc_(c := input_c; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L170)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f932c72937b07ab7"></a>
## `kputl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `long` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline int kputl ( long c , kstring_t * s )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kputl(c := input_c; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:244](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L244)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c72c7eb93234261"></a>
## `kputs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const char *` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline int kputs ( const char * p , kstring_t * s )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kputs(p := input_p; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:149](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e625cb1e50973be8"></a>
## `kputsn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const char *` | Parameter of the source C declaration. |
| `l` | `int` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline int kputsn ( const char * p , int l , kstring_t * s )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kputsn(p := input_p; l := input_l; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:132](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_974312389bc596d9"></a>
## `kputsn_`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const void *` | Parameter of the source C declaration. |
| `l` | `int` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline int kputsn_ ( const void * p , int l , kstring_t * s )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kputsn_(p := input_p; l := input_l; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L185)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efc48c116154e556"></a>
## `kputuw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `unsigned` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline int kputuw ( unsigned c , kstring_t * s )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kputuw(c := input_c; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:223](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75c86f02252f7967"></a>
## `kputw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `int` | Parameter of the source C declaration. |
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline int kputw ( int c , kstring_t * s )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kputw(c := input_c; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:201](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L201)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e04f1401b500c272"></a>
## `kr_drand_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `krng_t *` | Parameter of the source C declaration. |

```c
static inline double kr_drand_r ( krng_t * r )
```

**Native result:** `double`.

**Call shape:**

```lm2
seq\klib\kr_drand_r(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [krng.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5227200831c24753"></a>
## `kr_jump_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `krng_t *` | Parameter of the source C declaration. |

```c
static inline void kr_jump_r ( krng_t * r )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kr_jump_r(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [krng.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4bd0f812a24298f5"></a>
## `kr_rand_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `krng_t *` | Parameter of the source C declaration. |

```c
static inline uint64_t kr_rand_r ( krng_t * r )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
seq\klib\kr_rand_r(r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [krng.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15e106d5859a0bf6"></a>
## `kr_splitmix64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `uint64_t` | Parameter of the source C declaration. |

```c
static inline uint64_t kr_splitmix64 ( uint64_t x )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
seq\klib\kr_splitmix64(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [krng.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_876368020a19db7b"></a>
## `kr_srand_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `krng_t *` | Parameter of the source C declaration. |
| `seed` | `uint64_t` | Parameter of the source C declaration. |

```c
static inline void kr_srand_r ( krng_t * r , uint64_t seed )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kr_srand_r(r := input_r; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [krng.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f79ee37bb30d4da2"></a>
## `krealloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `km` | `void *` | Parameter of the source C declaration. |
| `ptr` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * krealloc ( void * km , void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\krealloc(km := input_km; ptr := input_ptr; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:15](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70387ab551504eea"></a>
## `krelocate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `km` | `void *` | Parameter of the source C declaration. |
| `ap` | `void *` | Parameter of the source C declaration. |
| `n_bytes` | `size_t` | Parameter of the source C declaration. |

```c
void * krelocate ( void * km , void * ap , size_t n_bytes )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\krelocate(km := input_km; ap := input_ap; n_bytes := input_n_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kalloc.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc2863b7a3402dba"></a>
## `ks_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline size_t ks_len ( kstring_t * s )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
seq\klib\ks_len(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:115](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36e1c3ab5cc97d26"></a>
## `ks_release`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline char * ks_release ( kstring_t * s )
```

Give ownership of the underlying buffer away to something else (making that something else responsible for freeing it), leaving the kstring_t empty and ready to be used again, or ready to go out of scope without needing free(str.s) to prevent a memory leak.

**Native result:** `char *`.

**Call shape:**

```lm2
seq\klib\ks_release(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:120](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L120) · [kstring.h:124](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L124)


<a id="method-capi_98f45ffff194b0e9"></a>
## `ks_resize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kstring_t *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
static inline int ks_resize ( kstring_t * s , size_t size )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ks_resize(s := input_s; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:96](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_285eea2cfa0cb52b"></a>
## `ks_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kstring_t *` | Parameter of the source C declaration. |

```c
static inline char * ks_str ( kstring_t * s )
```

**Native result:** `char *`.

**Call shape:**

```lm2
seq\klib\ks_str(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:110](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ef1fe81deae22a0"></a>
## `ksa_bwt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `unsigned char *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `k` | `int` | Parameter of the source C declaration. |

```c
int ksa_bwt ( unsigned char * text , int n , int k )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ksa_bwt(text := input_text; n := input_n; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ksa.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L10)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a62bb59ad999d66"></a>
## `ksa_bwt64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `unsigned char *` | Parameter of the source C declaration. |
| `n` | `int64_t` | Parameter of the source C declaration. |
| `k` | `int` | Parameter of the source C declaration. |

```c
int ksa_bwt64 ( unsigned char * text , int64_t n , int k )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ksa_bwt64(text := input_text; n := input_n; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ksa.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ccdc0bc387d82b22"></a>
## `ksa_sa`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `const unsigned char *` | Parameter of the source C declaration. |
| `suffix_array` | `int *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `k` | `int` | Parameter of the source C declaration. |

```c
int ksa_sa ( const unsigned char * text , int * suffix_array , int n , int k )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ksa_sa(text := input_text; suffix_array := input_suffix_array; n := input_n; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ksa.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L9)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a4b483227fbe3ae"></a>
## `ksa_sa64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `const unsigned char *` | Parameter of the source C declaration. |
| `suffix_array` | `int64_t *` | Parameter of the source C declaration. |
| `n` | `int64_t` | Parameter of the source C declaration. |
| `k` | `int` | Parameter of the source C declaration. |

```c
int ksa_sa64 ( const unsigned char * text , int64_t * suffix_array , int64_t n , int k )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ksa_sa64(text := input_text; suffix_array := input_suffix_array; n := input_n; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ksa.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L11)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6d933ac736dd654"></a>
## `kson_by_index`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const kson_node_t *` | Parameter of the source C declaration. |
| `i` | `long` | Parameter of the source C declaration. |

```c
static inline const kson_node_t * kson_by_index ( const kson_node_t * p , long i )
```

**Native result:** `const kson_node_t *`.

**Call shape:**

```lm2
seq\klib\kson_by_index(p := input_p; i := input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kson.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d3fc868c10ca42c"></a>
## `kson_by_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `const kson_node_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
static inline const kson_node_t * kson_by_key ( const kson_node_t * p , const char * key )
```

**Native result:** `const kson_node_t *`.

**Call shape:**

```lm2
seq\klib\kson_by_key(p := input_p; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kson.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a6994a7b0ac0713"></a>
## `kson_by_path`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `root` | `const kson_node_t *` | Parameter of the source C declaration. |
| `path_len` | `int` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
const kson_node_t * kson_by_path ( const kson_node_t * root , int path_len , ... )
```

**Native result:** `const kson_node_t *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kson.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc0a0cca7795359b"></a>
## `kson_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kson` | `kson_t *` | Parameter of the source C declaration. |

```c
void kson_destroy ( kson_t * kson )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kson_destroy(kson := input_kson)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kson.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_65c59da2d3e09df6"></a>
## `kson_format`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `root` | `const kson_node_t *` | Parameter of the source C declaration. |

```c
void kson_format ( const kson_node_t * root )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kson_format(root := input_root)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kson.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0425f146f2569bbb"></a>
## `kson_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `json` | `const char *` | Parameter of the source C declaration. |

```c
kson_t * kson_parse ( const char * json )
```

**Native result:** `kson_t *`.

**Call shape:**

```lm2
seq\klib\kson_parse(json := input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kson.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e23b2bd51ed296f3"></a>
## `ksplit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kstring_t *` | Parameter of the source C declaration. |
| `delimiter` | `int` | Parameter of the source C declaration. |
| `n` | `int *` | Parameter of the source C declaration. |

```c
static inline int * ksplit ( kstring_t * s , int delimiter , int * n )
```

Returns 's' split by delimiter, with *n being the number of components; NULL on failue.

**Native result:** `int *`.

**Call shape:**

```lm2
seq\klib\ksplit(s := input_s; delimiter := input_delimiter; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:266](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L266) · [kstring.h:270](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L270)


<a id="method-capi_4777eee2fcedbe54"></a>
## `ksplit_core`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `char *` | Parameter of the source C declaration. |
| `delimiter` | `int` | Parameter of the source C declaration. |
| `_max` | `int *` | Parameter of the source C declaration. |
| `_offsets` | `int * *` | Parameter of the source C declaration. |

```c
int ksplit_core ( char * s , int delimiter , int * _max , int * * _offsets )
```

s MUST BE a null terminated string; l = strlen(s)

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\ksplit_core(s := input_s; delimiter := input_delimiter; _max := input__max; _offsets := input__offsets)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.c:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.c#L64) · [kstring.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L74)


<a id="method-capi_592a35fedc146d3e"></a>
## `ksprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kstring_t *` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
int ksprintf ( kstring_t * s , const char * fmt , ... ) KS_ATTR_PRINTF ( 2 , 3 )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [kstring.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbdca4b3de7d1f52"></a>
## `kstrnstr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |
| `pat` | `const char *` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `_prep` | `int * *` | Parameter of the source C declaration. |

```c
char * kstrnstr ( const char * str , const char * pat , int n , int * * _prep )
```

**Native result:** `char *`.

**Call shape:**

```lm2
seq\klib\kstrnstr(str := input_str; pat := input_pat; n := input_n; _prep := input__prep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7bf61c60820554bc"></a>
## `kstrstr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |
| `pat` | `const char *` | Parameter of the source C declaration. |
| `_prep` | `int * *` | Parameter of the source C declaration. |

```c
char * kstrstr ( const char * str , const char * pat , int * * _prep )
```

**Native result:** `char *`.

**Call shape:**

```lm2
seq\klib\kstrstr(str := input_str; pat := input_pat; _prep := input__prep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b363cdd80130acb"></a>
## `kstrtok`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |
| `sep` | `const char *` | Parameter of the source C declaration. |
| `aux` | `ks_tokaux_t *` | Parameter of the source C declaration. |

```c
char * kstrtok ( const char * str , const char * sep , ks_tokaux_t * aux )
```

kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL. For efficiency, it is actually recommended to set both to NULL in the subsequent calls if sep is not changed.

**Native result:** `char *`.

**Call shape:**

```lm2
seq\klib\kstrtok(str := input_str; sep := input_sep; aux := input_aux)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L79) · [kstring.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L83)


<a id="method-capi_82b9d4ab2138a4b3"></a>
## `kt_for`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_threads` | `int` | Parameter of the source C declaration. |
| `func` | `void ( * ) ( void * , long , int )` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `n` | `long` | Parameter of the source C declaration. |

```c
void kt_for ( int n_threads , void ( * func ) ( void * , long , int ) , void * data , long n )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kt_for(n_threads := input_n_threads; func := input_func; data := input_data; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kthread.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_78ce89e770030eef"></a>
## `kt_forpool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `_fp` | `void *` | Parameter of the source C declaration. |
| `func` | `void ( * ) ( void * , long , int )` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `n` | `long` | Parameter of the source C declaration. |

```c
void kt_forpool ( void * _fp , void ( * func ) ( void * , long , int ) , void * data , long n )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kt_forpool(_fp := input__fp; func := input_func; data := input_data; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kthread.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_747c463067d38bd6"></a>
## `kt_forpool_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `_fp` | `void *` | Parameter of the source C declaration. |

```c
void kt_forpool_destroy ( void * _fp )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kt_forpool_destroy(_fp := input__fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kthread.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_070b45324d58ab3a"></a>
## `kt_forpool_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_threads` | `int` | Parameter of the source C declaration. |

```c
void * kt_forpool_init ( int n_threads )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\klib\kt_forpool_init(n_threads := input_n_threads)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kthread.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L11)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8efff6fdce9faf4f"></a>
## `kt_pipeline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n_threads` | `int` | Parameter of the source C declaration. |
| `func` | `void * ( * ) ( void * , int , void * )` | Parameter of the source C declaration. |
| `shared_data` | `void *` | Parameter of the source C declaration. |
| `n_steps` | `int` | Parameter of the source C declaration. |

```c
void kt_pipeline ( int n_threads , void * ( * func ) ( void * , int , void * ) , void * shared_data , int n_steps )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kt_pipeline(n_threads := input_n_threads; func := input_func; shared_data := input_shared_data; n_steps := input_n_steps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kthread.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L9)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_561dd46dd2579bcd"></a>
## `kurl_buflen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ku` | `kurl_t *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
int kurl_buflen ( kurl_t * ku , int len )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kurl_buflen(ku := input_ku; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_419fcb1ef4a5e3a0"></a>
## `kurl_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ku` | `kurl_t *` | Parameter of the source C declaration. |

```c
int kurl_close ( kurl_t * ku )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kurl_close(ku := input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4939f5d3b5eb24e3"></a>
## `kurl_destroy`

### Arguments

No arguments.

```c
void kurl_destroy ( void )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\klib\kurl_destroy()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [kurl.h:25](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_641b0b47e6c3d65c"></a>
## `kurl_dopen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fd` | `int` | Parameter of the source C declaration. |

```c
kurl_t * kurl_dopen ( int fd )
```

**Native result:** `kurl_t *`.

**Call shape:**

```lm2
seq\klib\kurl_dopen(fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f8e0bd2d1d84c821"></a>
## `kurl_eof`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ku` | `const kurl_t *` | Parameter of the source C declaration. |

```c
int kurl_eof ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kurl_eof(ku := input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75a1e06a63d62b87"></a>
## `kurl_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ku` | `const kurl_t *` | Parameter of the source C declaration. |

```c
int kurl_error ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kurl_error(ku := input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bd8691a0e231a6d6"></a>
## `kurl_fileno`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ku` | `const kurl_t *` | Parameter of the source C declaration. |

```c
int kurl_fileno ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kurl_fileno(ku := input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a4ddbf7679d72cd"></a>
## `kurl_init`

### Arguments

No arguments.

```c
int kurl_init ( void )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kurl_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [kurl.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0cca500a4b08c221"></a>
## `kurl_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `url` | `const char *` | Parameter of the source C declaration. |
| `opt` | `kurl_opt_t *` | Parameter of the source C declaration. |

```c
kurl_t * kurl_open ( const char * url , kurl_opt_t * opt )
```

**Native result:** `kurl_t *`.

**Call shape:**

```lm2
seq\klib\kurl_open(url := input_url; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b90ee98781deacbf"></a>
## `kurl_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ku` | `kurl_t *` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `nbytes` | `size_t` | Parameter of the source C declaration. |

```c
ssize_t kurl_read ( kurl_t * ku , void * buf , size_t nbytes )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
seq\klib\kurl_read(ku := input_ku; buf := input_buf; nbytes := input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23c9c8d4325d88b7"></a>
## `kurl_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ku` | `kurl_t *` | Parameter of the source C declaration. |
| `offset` | `off_t` | Parameter of the source C declaration. |
| `whence` | `int` | Parameter of the source C declaration. |

```c
off_t kurl_seek ( kurl_t * ku , off_t offset , int whence )
```

**Native result:** `off_t`.

**Call shape:**

```lm2
seq\klib\kurl_seek(ku := input_ku; offset := input_offset; whence := input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb43f7497500e365"></a>
## `kurl_tell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ku` | `const kurl_t *` | Parameter of the source C declaration. |

```c
off_t kurl_tell ( const kurl_t * ku )
```

**Native result:** `off_t`.

**Call shape:**

```lm2
seq\klib\kurl_tell(ku := input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kurl.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7ffd06d948c0176"></a>
## `kvsprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `kstring_t *` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
int kvsprintf ( kstring_t * s , const char * fmt , va_list ap ) KS_ATTR_PRINTF ( 2 , 0 )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\klib\kvsprintf(s := input_s; fmt := input_fmt; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kstring.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3a5a0cc000bbc49"></a>
## `lmx_klib_strdup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
static char * lmx_klib_strdup ( const char * s )
```

LMX adapter, MIT. Private ISO C99 replacement for the POSIX strdup calls. Upstream source is included by the wrapper only after standard headers.

**Native result:** `char *`.

**Call shape:**

```lm2
seq\klib\lmx_klib_strdup(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [c99_strdup.h:1](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L1) · [c99_strdup.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L7)
