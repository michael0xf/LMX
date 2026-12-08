# documents:fast_obj — method reference

Pinned source version: `v1.3`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_9b483bfca972ec7c"></a>
## `fast_obj_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mesh` | `@fastObjMesh` | Loaded OBJ mesh owning vertex, normal, texture-coordinate, face and material arrays. † |

```c
void fast_obj_destroy ( fastObjMesh * mesh )
```

**Native result:** `void`.

**Call shape [`fast_obj_destroy`](../image.lm2#L74832):**

```lm2
image\scene\fast_obj\fast_obj_destroy(input_mesh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fast_obj.h:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1378)

Source: [fast_obj.h:177](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L177)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [Repository: fast_obj: fast_obj_destroy](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L177)


<a id="method-capi_41fe1c6e5be4d9fe"></a>
## `fast_obj_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@fastObjMesh`.

```c
fastObjMesh * fast_obj_read ( const char * path )
```

**Native result:** `fastObjMesh *`.

**Call shape [`fast_obj_read`](../image.lm2#L74789):**

```lm2
image\scene\fast_obj\fast_obj_read(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fast_obj.h:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1411)

Source: [fast_obj.h:175](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L175)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [Repository: fast_obj: fast_obj_read](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L175)


<a id="method-capi_5849ffce6b154bdf"></a>
## `fast_obj_read_with_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `callbacks` | `@const_fastObjCallbacks` | Custom file-operation callbacks for opening, reading, obtaining the size and closing OBJ-related input. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `@fastObjMesh`.

```c
fastObjMesh * fast_obj_read_with_callbacks ( const char * path , const fastObjCallbacks * callbacks , void * user_data )
```

**Native result:** `fastObjMesh *`.

**Call shape [`fast_obj_read_with_callbacks`](../image.lm2#L74823):**

```lm2
image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fast_obj.h:1423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1423)

Source: [fast_obj.h:176](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L176)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [Repository: fast_obj: fast_obj_read_with_callbacks](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L176)
