# bundles_extra:cute_aseprite — method reference

Pinned source version: `1.04`. License: zlib (selected alternative; public-domain alternative also retained).

<a id="example"></a>
## LMX example · `cute_aseprite_load_from_file`

Open a missing file named `absent.aseprite`. Pass a C string for the path and a null context for the default allocator.

```lm2
OpenMissingSprite:
    const_char_ptr: filename
    @: allocator
    return: @image\sprite\cute_aseprite\ase_t
    run:
        return: image\sprite\cute_aseprite\cute_aseprite_load_from_file(filename allocator)
```

The loader returns a null pointer. Check the document before accessing its frames.

[`cute_aseprite_load_from_file`](#method-capi_b2567857a78fadec)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_eb71cc28916198ee"></a>
## `cute_aseprite_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aseprite` | `@ase_t` | Loaded Aseprite document owning frames, layers, cels and animation metadata. † |

```c
void cute_aseprite_free ( ase_t * aseprite )
```

**Native result:** `void`.

**Call shape [`cute_aseprite_free`](../image.lm2#L76743):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
```

**Implementation in header:** [cute_aseprite.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-1294)

Source: [cute_aseprite.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b2567857a78fadec"></a>
## `cute_aseprite_load_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `mem_ctx` | `@` | Application context forwarded to the Aseprite loader's allocation callbacks. † |

**LMX result type:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )
```

**Native result:** `ase_t *`.

**Call shape [`cute_aseprite_load_from_file`](../image.lm2#L76720):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
```

**Implementation in header:** [cute_aseprite.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-866)

Source: [cute_aseprite.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_99b452c5565428c3"></a>
## `cute_aseprite_load_from_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memory` | `const_void_ptr` | Encoded Aseprite file bytes to parse from memory. † |
| `size` | `int` | Number of encoded Aseprite input bytes. † |
| `mem_ctx` | `@` | Application context forwarded to the Aseprite loader's allocation callbacks. † |

**LMX result type:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )
```

**Native result:** `ase_t *`.

**Call shape [`cute_aseprite_load_from_memory`](../image.lm2#L76734):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
```

**Implementation in header:** [cute_aseprite.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-938)

Source: [cute_aseprite.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Sprite (computer graphics)](https://en.wikipedia.org/wiki/Sprite_%28computer_graphics%29) · [Repository: cute_aseprite](https://github.com/RandyGaul/cute_headers)
