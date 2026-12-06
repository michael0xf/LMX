# systems:microtar — method reference

Pinned source version: `v0.1.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_cca171f37c2023c0"></a>
## `mtar_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |

```c
int mtar_close ( mtar_t * tar )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_close(tar := input_tar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:66](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_111876a16fbcacac"></a>
## `mtar_finalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |

```c
int mtar_finalize ( mtar_t * tar )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_finalize(tar := input_tar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:79](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11a12f4594220cea"></a>
## `mtar_find`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `h` | `mtar_header_t *` | Parameter of the source C declaration. |

```c
int mtar_find ( mtar_t * tar , const char * name , mtar_header_t * h )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_find(tar := input_tar; name := input_name; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:71](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1ae9b003cb45e02"></a>
## `mtar_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |

```c
int mtar_next ( mtar_t * tar )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_next(tar := input_tar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:70](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ee291788cf66b28"></a>
## `mtar_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `mode` | `const char *` | Parameter of the source C declaration. |

```c
int mtar_open ( mtar_t * tar , const char * filename , const char * mode )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_open(tar := input_tar; filename := input_filename; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:65](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_423c7d59fa1ed388"></a>
## `mtar_read_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `ptr` | `void *` | Parameter of the source C declaration. |
| `size` | `unsigned` | Parameter of the source C declaration. |

```c
int mtar_read_data ( mtar_t * tar , void * ptr , unsigned size )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_read_data(tar := input_tar; ptr := input_ptr; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:73](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77ed8f2eca2347c3"></a>
## `mtar_read_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `h` | `mtar_header_t *` | Parameter of the source C declaration. |

```c
int mtar_read_header ( mtar_t * tar , mtar_header_t * h )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_read_header(tar := input_tar; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:72](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06b4c6c00e0ad7a1"></a>
## `mtar_rewind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |

```c
int mtar_rewind ( mtar_t * tar )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_rewind(tar := input_tar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:69](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a978d58cd6b21922"></a>
## `mtar_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `pos` | `unsigned` | Parameter of the source C declaration. |

```c
int mtar_seek ( mtar_t * tar , unsigned pos )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_seek(tar := input_tar; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:68](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e87b93434283606d"></a>
## `mtar_strerror`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `err` | `int` | Parameter of the source C declaration. |

```c
const char * mtar_strerror ( int err )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\microtar\mtar_strerror(err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:63](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a77791e16179c5fb"></a>
## `mtar_write_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `unsigned` | Parameter of the source C declaration. |

```c
int mtar_write_data ( mtar_t * tar , const void * data , unsigned size )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_write_data(tar := input_tar; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:78](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d1c70396ff66794"></a>
## `mtar_write_dir_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
int mtar_write_dir_header ( mtar_t * tar , const char * name )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_write_dir_header(tar := input_tar; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:77](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b20585f4eb9815a5"></a>
## `mtar_write_file_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `size` | `unsigned` | Parameter of the source C declaration. |

```c
int mtar_write_file_header ( mtar_t * tar , const char * name , unsigned size )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_write_file_header(tar := input_tar; name := input_name; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:76](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d312216e6c118e2"></a>
## `mtar_write_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tar` | `mtar_t *` | Parameter of the source C declaration. |
| `h` | `const mtar_header_t *` | Parameter of the source C declaration. |

```c
int mtar_write_header ( mtar_t * tar , const mtar_header_t * h )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\microtar\mtar_write_header(tar := input_tar; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microtar.h:75](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
