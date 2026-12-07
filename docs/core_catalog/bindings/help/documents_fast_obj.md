# documents:fast_obj — method reference

Pinned source version: `v1.3`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_9b483bfca972ec7c"></a>
## `fast_obj_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mesh` | `@c.fastObjMesh` | — |

```c
void fast_obj_destroy ( fastObjMesh * mesh )
```

**Native result:** `void`.

**Call shape [`fast_obj_destroy`](../image.lm2#L66012):**

```lm2
image\scene\fast_obj\fast_obj_destroy(input_mesh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fast_obj.h:177](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L177)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41fe1c6e5be4d9fe"></a>
## `fast_obj_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_documents_fast_obj_readonly_char_e97410b82a` | — |

```c
fastObjMesh * fast_obj_read ( const char * path )
```

**Native result:** `fastObjMesh *`.

**Call shape [`fast_obj_read`](../image.lm2#L65989):**

```lm2
image\scene\fast_obj\fast_obj_read(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fast_obj.h:175](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L175)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5849ffce6b154bdf"></a>
## `fast_obj_read_with_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_documents_fast_obj_readonly_char_e97410b82a` | — |
| `callbacks` | `c.lmx_documents_fast_obj_readonly_fastObjCallbacks_8af222888f` | — |
| `user_data` | `@` | — |

```c
fastObjMesh * fast_obj_read_with_callbacks ( const char * path , const fastObjCallbacks * callbacks , void * user_data )
```

**Native result:** `fastObjMesh *`.

**Call shape [`fast_obj_read_with_callbacks`](../image.lm2#L66003):**

```lm2
image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fast_obj.h:176](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L176)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
