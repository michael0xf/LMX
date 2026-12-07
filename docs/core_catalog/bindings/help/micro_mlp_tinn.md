# micro_mlp:tinn — method reference

Pinned source version: `pinned snapshot 2020-11-27`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_dc5efa89fe030619"></a>
## `xtbuild`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nips` | `int` | — |
| `nhid` | `int` | — |
| `nops` | `int` | — |

```c
Tinn xtbuild ( int nips , int nhid , int nops )
```

**Native result:** `Tinn`.

**Call shape [`xtbuild`](../ml.lm2#L6969):**

```lm2
ml\tinn\xtbuild(input_nips input_nhid input_nops)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:32](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d55539903135f7aa"></a>
## `xtfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `c.Tinn` | — |

```c
void xtfree ( Tinn )
```

**Native result:** `void`.

**Call shape [`xtfree`](../ml.lm2#L6945):**

```lm2
ml\tinn\xtfree(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:38](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eca9a9b4dece9642"></a>
## `xtload`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_micro_mlp_tinn_readonly_char_a1e8ea21e9` | — |

```c
Tinn xtload ( const char * path )
```

**Native result:** `Tinn`.

**Call shape [`xtload`](../ml.lm2#L6955):**

```lm2
ml\tinn\xtload(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:36](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_443aee4db27f1894"></a>
## `xtpredict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `c.Tinn` | — |
| `in` | `c.lmx_micro_mlp_tinn_readonly_float_0ec95192c8` | — |

```c
float * xtpredict ( Tinn , const float * in )
```

**Native result:** `float *`.

**Call shape [`xtpredict`](../ml.lm2#L6992):**

```lm2
ml\tinn\xtpredict(input_arg1 input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:28](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e5e534ece637e10"></a>
## `xtprint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `c.lmx_micro_mlp_tinn_readonly_float_0ec95192c8` | — |
| `size` | `c.lmx_micro_mlp_tinn_readonly_int_a177cf1c4d` | — |

```c
void xtprint ( const float * arr , const int size )
```

Prints an array of floats. Useful for printing predictions.

**Native result:** `void`.

**Call shape [`xtprint`](../ml.lm2#L7020):**

```lm2
ml\tinn\xtprint(input_arr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.c:169](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.c#L169) · [Tinn.h:40](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)


<a id="method-capi_9fbc28e9544b86e3"></a>
## `xtsave`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `c.Tinn` | — |
| `path` | `c.lmx_micro_mlp_tinn_readonly_char_a1e8ea21e9` | — |

```c
void xtsave ( Tinn , const char * path )
```

**Native result:** `void`.

**Call shape [`xtsave`](../ml.lm2#L6980):**

```lm2
ml\tinn\xtsave(input_arg1 input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:34](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4fb2d4d5251fa733"></a>
## `xttrain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `c.Tinn` | — |
| `in` | `c.lmx_micro_mlp_tinn_readonly_float_0ec95192c8` | — |
| `tg` | `c.lmx_micro_mlp_tinn_readonly_float_0ec95192c8` | — |
| `rate` | `float` | — |

```c
float xttrain ( Tinn , const float * in , const float * tg , float rate )
```

**Native result:** `float`.

**Call shape [`xttrain`](../ml.lm2#L7008):**

```lm2
ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [Tinn.h:30](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
