# bundles_extra:cute_aseprite — method reference

Pinned source version: `1.04`. License: zlib (selected alternative; public-domain alternative also retained).

<a id="example"></a>
## LMX example · `cute_aseprite_load_from_file`

Open a missing file named `absent.aseprite`. Pass a C string for the path and a null context for the default allocator.

```lm2
OpenMissingSprite:
    const: filename :@char
    allocator :@
    return: @image.sprite\cute_aseprite\ase_t
    run:
        return: image.sprite\cute_aseprite\cute_aseprite_load_from_file(filename allocator)
```

The loader returns a null pointer. Check the document before accessing its frames.

[`cute_aseprite_load_from_file`](#method-capi_b2567857a78fadec)

## Practical examples

- [Read an Aseprite layer and pixel](#scenario-more_systems_aseprite_pixel)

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

**Call shape [`cute_aseprite_free`](../image.lm2#L73433):**

```lm2
image.sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
```

**Implementation in header:** [cute_aseprite.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-1294) · [LMX adapter: image.lm2:73429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73429)

Source: [cute_aseprite.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-109) · [LMX adapter: image.lm2:73429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73429)

[Explore: How sprites form animated scenes and are drawn in batches](../../../../html/read.html?doc=html/reading/sprites.en.md&lang=en)


<a id="method-capi_b2567857a78fadec"></a>
## `cute_aseprite_load_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `mem_ctx` | `@` | Application context forwarded to the Aseprite loader's allocation callbacks. † |

**LMX result type:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )
```

**Native result:** `ase_t *`.

**Call shape [`cute_aseprite_load_from_file`](../image.lm2#L73410):**

```lm2
image.sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
```

**Implementation in header:** [cute_aseprite.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-866) · [LMX adapter: image.lm2:73403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73403)

Source: [cute_aseprite.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-107) · [LMX adapter: image.lm2:73403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73403)

[Explore: How sprites form animated scenes and are drawn in batches](../../../../html/read.html?doc=html/reading/sprites.en.md&lang=en)


<a id="method-capi_99b452c5565428c3"></a>
## `cute_aseprite_load_from_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memory` | `const: @` | Encoded Aseprite file bytes to parse from memory. † |
| `size` | `int` | Number of encoded Aseprite input bytes. † |
| `mem_ctx` | `@` | Application context forwarded to the Aseprite loader's allocation callbacks. † |

**LMX result type:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )
```

**Native result:** `ase_t *`.

**Call shape [`cute_aseprite_load_from_memory`](../image.lm2#L73424):**

```lm2
image.sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
```

**Implementation in header:** [cute_aseprite.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-938) · [LMX adapter: image.lm2:73415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73415)

Source: [cute_aseprite.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=en#line-108) · [LMX adapter: image.lm2:73415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73415)

[Explore: How sprites form animated scenes and are drawn in batches](../../../../html/read.html?doc=html/reading/sprites.en.md&lang=en)

<a id="scenario-more_systems_aseprite_pixel"></a>
**Read an Aseprite layer and pixel**

Give the loader a small Aseprite file with one frame and one layer. The frame lasts 100 ms and contains a single RGBA pixel.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsAsepritePixel:
    return: int
    run:
        sprite :@image.sprite\cute_aseprite\ase_t image.sprite\cute_aseprite\cute_aseprite_load_from_memory(@(more_systems_media.SystemsFixtures\aseprite[0]) length(more_systems_media.SystemsFixtures\aseprite) 0)
        standard.assert(sprite != 0 && sprite\w = 1 && sprite\h = 1)
        standard.assert(sprite\frame_count = 1 && sprite\layer_count = 1)
        standard.assert(sprite\frames[0]\duration_milliseconds = 100)
        standard.assert(sprite\frames[0]\pixels[0]\r = 23 && sprite\frames[0]\pixels[0]\g = 67)
        standard.assert(sprite\frames[0]\pixels[0]\b = 101 && sprite\frames[0]\pixels[0]\a = 255)
        image.sprite\cute_aseprite\cute_aseprite_free(sprite)
        standard.puts("Aseprite: 1 frame, 100 ms, RGBA (23,67,101,255)")
        return: 0
```

The dimensions are 1 × 1 and the colour is (23, 67, 101, 255). Releasing the object also releases its frames and layers.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.lm3&lang=en&ref=main#line-1)
