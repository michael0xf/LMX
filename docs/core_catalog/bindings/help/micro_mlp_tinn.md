# micro_mlp:tinn — method reference

Pinned source version: `pinned snapshot 2020-11-27`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_dc5efa89fe030619"></a>
## `xtbuild`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nips` | `int` | Parameter of the source C declaration. |
| `nhid` | `int` | Parameter of the source C declaration. |
| `nops` | `int` | Parameter of the source C declaration. |

```c
Tinn xtbuild ( int nips , int nhid , int nops )
```

**Native result:** `Tinn`.

**Call shape:**

```lm2
ml\tinn\xtbuild(nips := input_nips; nhid := input_nhid; nops := input_nops)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:32](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d55539903135f7aa"></a>
## `xtfree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Parameter of the source C declaration. |

```c
void xtfree ( Tinn )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\tinn\xtfree(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:38](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eca9a9b4dece9642"></a>
## `xtload`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |

```c
Tinn xtload ( const char * path )
```

**Native result:** `Tinn`.

**Call shape:**

```lm2
ml\tinn\xtload(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:36](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_443aee4db27f1894"></a>
## `xtpredict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Parameter of the source C declaration. |
| `in` | `const float *` | Parameter of the source C declaration. |

```c
float * xtpredict ( Tinn , const float * in )
```

**Native result:** `float *`.

**Call shape:**

```lm2
ml\tinn\xtpredict(arg1 := input_arg1; in := input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:28](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e5e534ece637e10"></a>
## `xtprint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arr` | `const float *` | Parameter of the source C declaration. |
| `size` | `const int` | Parameter of the source C declaration. |

```c
void xtprint ( const float * arr , const int size )
```

Prints an array of floats. Useful for printing predictions.

**Native result:** `void`.

**Call shape:**

```lm2
ml\tinn\xtprint(arr := input_arr; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.c:169](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.c#L169) · [Tinn.h:40](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)


<a id="method-capi_9fbc28e9544b86e3"></a>
## `xtsave`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |

```c
void xtsave ( Tinn , const char * path )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\tinn\xtsave(arg1 := input_arg1; path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:34](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4fb2d4d5251fa733"></a>
## `xttrain`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Parameter of the source C declaration. |
| `in` | `const float *` | Parameter of the source C declaration. |
| `tg` | `const float *` | Parameter of the source C declaration. |
| `rate` | `float` | Parameter of the source C declaration. |

```c
float xttrain ( Tinn , const float * in , const float * tg , float rate )
```

**Native result:** `float`.

**Call shape:**

```lm2
ml\tinn\xttrain(arg1 := input_arg1; in := input_in; tg := input_tg; rate := input_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:30](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
