# bundles_extra:cute_aseprite — method reference

Pinned source version: `1.04`. License: zlib (selected alternative; public-domain alternative also retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_eb71cc28916198ee"></a>
## `cute_aseprite_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `aseprite` | `ase_t *` | Parameter of the source C declaration. |

```c
void cute_aseprite_free ( ase_t * aseprite )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\sprite\cute_aseprite\cute_aseprite_free(aseprite := input_aseprite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_aseprite.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2567857a78fadec"></a>
## `cute_aseprite_load_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `mem_ctx` | `void *` | Parameter of the source C declaration. |

```c
ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )
```

**Native result:** `ase_t *`.

**Call shape:**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_file(path := input_path; mem_ctx := input_mem_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_aseprite.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99b452c5565428c3"></a>
## `cute_aseprite_load_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memory` | `const void *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |
| `mem_ctx` | `void *` | Parameter of the source C declaration. |

```c
ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )
```

**Native result:** `ase_t *`.

**Call shape:**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_memory(memory := input_memory; size := input_size; mem_ctx := input_mem_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_aseprite.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
