# documents:fast_obj — method reference

Pinned source version: `v1.3`. License: MIT.

<a id="example"></a>
## LMX example · `fast_obj_read_with_callbacks`

Supply the path `unused.obj` and null pointers for the file callbacks and their context. This exercises the loader without file access.

```lm2
MissingFileHandlers:
    const: @char: filename
    const: @image\scene\fast_obj\fastObjCallbacks: handlers
    @: context
    return: @image\scene\fast_obj\fastObjMesh
    run:
        return: image\scene\fast_obj\fast_obj_read_with_callbacks(filename handlers context)
```

The loader returns a null pointer before opening the file. Reading the mesh requires the callback table.

[`fast_obj_read_with_callbacks`](#method-capi_5849ffce6b154bdf)

## Practical examples

- [Read a Wavefront OBJ triangle](#scenario-more_data_fast_obj_triangle)

## Function examples

[`fast_obj_read`](#worked-capi_41fe1c6e5be4d9fe)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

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

**Call shape [`fast_obj_destroy`](../image.lm2#L74187):**

```lm2
image\scene\fast_obj\fast_obj_destroy(input_mesh)
```

**Implementation in header:** [fast_obj.h:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1378) · [LMX adapter: image.lm2:74183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74183)

Source: [fast_obj.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-177) · [LMX adapter: image.lm2:74183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74183)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [C source: fast_obj.h:177 (fast_obj: fast_obj_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-177) · [LMX adapter: image.lm2:74183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74183)


<a id="method-capi_41fe1c6e5be4d9fe"></a>
## `fast_obj_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@fastObjMesh`.

```c
fastObjMesh * fast_obj_read ( const char * path )
```

**Native result:** `fastObjMesh *`.

**Call shape [`fast_obj_read`](../image.lm2#L74143):**

```lm2
image\scene\fast_obj\fast_obj_read(input_path)
```

<a id="worked-capi_41fe1c6e5be4d9fe"></a>
**LMX example · `fast_obj_read`**

Save the address returned by `fast_obj_read` and check it before accessing the data.

```lm2
@image\scene\fast_obj\fastObjMesh: address := image\scene\fast_obj\fast_obj_read(path)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [fast_obj.h:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1411) · [LMX adapter: image.lm2:74138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74138)

Source: [fast_obj.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-175) · [LMX adapter: image.lm2:74138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74138)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [C source: fast_obj.h:175 (fast_obj: fast_obj_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-175) · [LMX adapter: image.lm2:74138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74138)

<a id="scenario-more_data_fast_obj_triangle"></a>
**Read a Wavefront OBJ triangle**

Write a small OBJ containing three vertices and one face, then read it with fast_obj. Vertex indices start at one; element zero is reserved.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"

FastObjTriangle:
    return: int
    run:
        []char: obj := "v 0 0 0\nv 2 0 0\nv 0 3 0\nf 1 2 3\n\0"
        @Standard\File: file := Standard\fopen("triangle.obj", "wb")
        Standard\assert(file != 0)
        Standard\assert(Standard\fwrite(@obj[0], 1, Standard\strlen(@obj[0]), file) = Standard\strlen(@obj[0]))
        Standard\assert(Standard\fclose(file) = 0)
        @image\scene\fast_obj\fastObjMesh: mesh := image\scene\fast_obj_read("triangle.obj")
        Standard\assert(mesh != 0 && mesh\face_count = 1 && mesh\face_vertices[0] = 3)
        Standard\assert(mesh\indices[0]\p = 1 && mesh\indices[1]\p = 2 && mesh\indices[2]\p = 3)
        Standard\assert(mesh\positions[6] = 2 && mesh\positions[10] = 3)
        image\scene\fast_obj_destroy(mesh)
        Standard\assert(Standard\remove("triangle.obj") = 0)
        Standard\puts("triangle: 3 vertices, 1 face")
        return: 0
```

Check the face corner count, indices 1, 2, 3 and vertex coordinates. Release the mesh and remove the temporary file after checking it.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fast_obj_triangle.lm3&lang=en&ref=main#line-1)


<a id="method-capi_5849ffce6b154bdf"></a>
## `fast_obj_read_with_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `callbacks` | `const: @fastObjCallbacks` | Custom file-operation callbacks for opening, reading, obtaining the size and closing OBJ-related input. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `@fastObjMesh`.

```c
fastObjMesh * fast_obj_read_with_callbacks ( const char * path , const fastObjCallbacks * callbacks , void * user_data )
```

**Native result:** `fastObjMesh *`.

**Call shape [`fast_obj_read_with_callbacks`](../image.lm2#L74178):**

```lm2
image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
```

**Implementation in header:** [fast_obj.h:1423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-1423) · [LMX adapter: image.lm2:74168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74168)

Source: [fast_obj.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-176) · [LMX adapter: image.lm2:74168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74168)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Wavefront .obj file](https://en.wikipedia.org/wiki/Wavefront_.obj_file) · [C source: fast_obj.h:176 (fast_obj: fast_obj_read_with_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffast_obj%2Ffast_obj.h&lang=en#line-176) · [LMX adapter: image.lm2:74168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74168)
