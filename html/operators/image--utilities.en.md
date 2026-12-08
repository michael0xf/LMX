# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L77065) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2337) | PNG processing and DEFLATE decompression. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67588) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71783) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73183) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68633) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSBMP | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L67081) | Analyze BMP and ICO data, select the closest icon size and decode through caller-supplied bitmap callbacks. |

<a id="purpose-utilities"></a>
## Contexts, memory and diagnostics

Contexts hold decoder settings and working storage. The same source collection also supplies independent helpers for containers, integer arithmetic, noise and waveform synthesis; they are separated by purpose below.

<a id="family-utilities-wave"></a>
### Waveform synthesis

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `hex` | Wave generator state. |
| `num_samples`, `output`, `freq` | Output sample count, destination array and frequency in cycles per sample. |
| `reflect`, `peak_time`, `half_height`, `zero_wait` | Wave shape: reflection, peak position, value at the half-period endpoint and zero-level pause. |
| `width`, `oversample`, `user_buffer` | Working-filter settings and application-supplied work storage. |

- [`image\hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L77919)

  see docs above for description

  **Call shape [`hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L77919):**

  ```lm2
  image\stb\hexwave_change(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_hexwave.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-287)

  Source: [stb_hexwave.h:242](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L242) · [stb_hexwave.h:249](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9ffe55bb7492a493).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L77929)

  user_buffer: pass in same parameter as passed to hexwave_init

  **Call shape [`hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L77929):**

  ```lm2
  image\stb\hexwave_create(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_hexwave.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-297)

  Source: [stb_hexwave.h:239](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L239) · [stb_hexwave.h:241](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_612c5e95808b5b36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L77832)

  buffer should be NULL or must be 4*(width*(oversample+1)*2 +

  **Call shape [`hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L77832):**

  ```lm2
  image\stb\hexwave_init(input_width input_oversample input_user_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_hexwave.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-557)

  Source: [stb_hexwave.h:556](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L556) · [stb_hexwave.h:228](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_bb1dbabe2b2e2978).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L79616)

  width: size of BLEP, from 4..64, larger is slower & more memory but less aliasing oversample: 2+, number of subsample positions, larger uses more memory but less noise 16*width*(oversample+1) bytes, must stay allocated as long as library is used technically it only needs: 8*( width * (oversample + 1)) + 8*((width * oversample) + 1) bytes

  **Call shape [`hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L79616):**

  ```lm2
  image\stb\hexwave_shutdown(input_user_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_hexwave.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-546)

  Source: [stb_hexwave.h:229](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L229) · [stb_hexwave.h:238](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_91d4e43789850ccd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L78314)

  see docs

  **Call shape [`hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L78314):**

  ```lm2
  image\stb\hexwave_generate_samples(input_output input_num_samples input_hex input_freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_hexwave.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-418)

  Source: [stb_hexwave.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L250) · [stb_hexwave.h:252](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_16f4cf6b52e69e2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="family-utilities-arithmetic"></a>
### Integer arithmetic and noise

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `value_to_be_divided`, `value_to_divide_by` | Dividend and divisor. floor/ceil/trunc suffixes select quotient rounding and the corresponding remainder. |

- [`image\stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L77340)

  **Call shape [`stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L77340):**

  ```lm2
  image\stb\stb_div_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_divide.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-115)

  Source: [stb_divide.h:83](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6da1feb467611d74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L77346)

  **Call shape [`stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L77346):**

  ```lm2
  image\stb\stb_div_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_divide.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-106)

  Source: [stb_divide.h:82](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_39ab95dbb7d5c659).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L77352)

  **Call shape [`stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L77352):**

  ```lm2
  image\stb\stb_div_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_divide.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-101)

  Source: [stb_divide.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_39e65f8f6d8fb969).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L77358)

  **Call shape [`stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L77358):**

  ```lm2
  image\stb\stb_mod_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_divide.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-138)

  Source: [stb_divide.h:86](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fb06337e95c622d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L77364)

  **Call shape [`stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L77364):**

  ```lm2
  image\stb\stb_mod_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_divide.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-129)

  Source: [stb_divide.h:85](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cf6cf2931639ebc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L77370)

  **Call shape [`stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L77370):**

  ```lm2
  image\stb\stb_mod_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_divide.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-124)

  Source: [stb_divide.h:84](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5b1fcd9f44886e77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="example-capi_6da1feb467611d74"></a>
#### Call template: `image\stb_div_eucl`

Use Euclidean integer division so the remainder is nonnegative.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: value_to_be_divided
        int: value_to_divide_by
        return: int
        run:
            return: image\stb_div_eucl(value_to_be_divided value_to_divide_by)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `value_to_be_divided` | `-7` — Signed dividend. |
| `value_to_divide_by` | `3` — Nonzero positive divisor. |

The check expects the native result: `-3`.

[LMX example](../../docs/core_catalog/bindings/base_stb.help.lm2#L56) · [LMX test](../../docs/core_catalog/bindings/base_stb.help.lm2#L70)

Test execution status: `NOT_RUN`.

<a id="family-utilities-errors"></a>
### Error messages

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `err` | Error code for spng_strerror. stbi_failure_reason takes no arguments and returns the decoder’s last failure description. |

- [`image\spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L67606)

  **Upstream usage excerpt:**

  ```c
  /* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
  ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

  if(ret)
  {
      printf("spng_encode_image() error: %s\n", spng_strerror(ret));
      goto encode_error;
  }

  size_t png_size;
  void *png_buf = NULL;

  /* Get the internal buffer of the finished PNG */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L67606):**

  ```lm2
  image\libspng\spng_strerror(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:6041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6041)

  Source: [spng.h:530](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530) · [example.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_62a2bb3ea6e3219e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_strerror](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530)

- [`image\stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L79486)

  **Call shape [`stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L79486):**

  ```lm2
  image\stb\stbi_failure_reason()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [stb_image.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1033)

  Source: [stb_image.h:530](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9faf0fed717456d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_failure_reason](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L530)

<a id="family-utilities-memory"></a>
### Memory and cleanup

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `info` | Context or image description being finalized. |
| `p`, `ptr`, `img`, `retval_from_stbi_load` | Allocated storage to release through the matching library. |
| `size`, `sz`, `nelem` | Requested allocation size or element count. |
| `file`, `line` | Call-site information for allocation tracking. |

- [`image\WebPFree`](../../docs/core_catalog/bindings/image.lm2#L71102)

  Releases memory returned by the WebPDecode*() functions (from decode.h).

  **Upstream usage excerpt:**

  ```c
  }

  void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
    if (args != NULL) {
      if (args->own_argv) {
        WebPFree((void*)args->argv);
        WebPDataClear(&args->argv_data);
      }
      ResetCommandLineArguments(0, NULL, args);
    }
  }

  #define MAX_ARGC 16384
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN.

  **Call shape [`WebPFree`](../../docs/core_catalog/bindings/image.lm2#L71102):**

  ```lm2
  image\libwebp\WebPFree(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-230)

  Source: [types.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L86) · [types.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3cb9e938104f69fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L71499)

  Allocates 'size' bytes of memory. Returns NULL upon error. Memory must be deallocated by calling WebPFree(). This function is made available by the core 'libwebp' library.

  **Upstream usage excerpt:**

  ```c

  if (!ExUtilReadFileToWebPData(argv[0], &args->argv_data)) {
    return 0;
  }
  args->own_argv = 1;
  args->argv = (const char**)WebPMalloc(MAX_ARGC * sizeof(*args->argv));
  if (args->argv == NULL) {
    ExUtilDeleteCommandLineArguments(args);
    return 0;
  }

  argc = 0;
  for (cur = strtok((char*)args->argv_data.bytes, sep);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Execution: NOT_RUN.

  **Call shape [`WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L71499):**

  ```lm2
  image\libwebp\WebPMalloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-226)

  Source: [utils.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/utils/utils.c#L224) · [types.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_07bd0548b060a900).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L67229)

  Finalise a BMP prior to destruction.

  **Call shape [`bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L67229):**

  ```lm2
  image\libnsbmp\bmp_finalise(input_bmp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libnsbmp.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1378)

  Source: [libnsbmp.c:1377](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1377) · [libnsbmp.h:234](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_ddb85dd0680666f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [Repository: libnsbmp: bmp_finalise](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L239)

- [`image\cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2594)

  **Call shape [`cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2594):**

  ```lm2
  image\cute_png\cp_free_indexed_png(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_png.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1544)

  Source: [cute_png.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_abf6533300e25000).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2568)

  **Call shape [`cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2568):**

  ```lm2
  image\cute_png\cp_free_png(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_png.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1352)

  Source: [cute_png.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_4f6ded70ef9f9e9e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L67239)

  Finalise an ICO prior to destruction.

  **Call shape [`ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L67239):**

  ```lm2
  image\libnsbmp\ico_finalise(input_ico)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libnsbmp.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1390)

  Source: [libnsbmp.c:1389](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1389) · [libnsbmp.h:241](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_84657458d9a27d69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [Repository: libnsbmp: ico_finalise](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L246)

- [`image\lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72783)

  destructs the LodePNGInfo and brings it to invalid state, requiring lodepng_info_init again before reusing it

  **Call shape [`lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72783):**

  ```lm2
  image\lodepng\lodepng_info_cleanup(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3404)

  Source: [lodepng.h:774](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L774) · [lodepng.h:775](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L775)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ca76d96009c1d12e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_info_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L775)

- [`image\lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72799)

  destructs the LodePNGState and brings it to invalid state, requiring lodepng_info_init again before reusing it

  **Upstream usage excerpt:**

  ```c
    free(png);

    /*use image here*/
    /*state contains extra information about the PNG such as text chunks, ...*/

    lodepng_state_cleanup(&state);
    free(image);
  }

  int main(int argc, char *argv[]) {
    const char* filename = argc > 1 ? argv[1] : "test.png";

    decodeOneStep(filename);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  **Call shape [`lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72799):**

  ```lm2
  image\lodepng\lodepng_state_cleanup(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5656)

  Source: [lodepng.h:973](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L973) · [lodepng.h:974](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L974)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_6d79e94d0697cc07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_state_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L974)

- [`image\njDone`](../../docs/core_catalog/bindings/image.lm2#L73259)

  njDone: Uninitialize NanoJPEG. Resets NanoJPEG's internal state and frees all memory that has been allocated at run-time by NanoJPEG. It is still possible to decode another image after a njDone() call.

  **Call shape [`njDone`](../../docs/core_catalog/bindings/image.lm2#L73259):**

  ```lm2
  image\nanojpeg\njDone()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nanojpeg.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-873)

  Source: [nanojpeg.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L167) · [nanojpeg.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_7ebc52cc054eafed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L68317)

  **Upstream usage excerpt:**

  ```c
      /* User owns the buffer after a successful call */
      free(png_buf);

  encode_error:

      spng_ctx_free(ctx);

      return ret;
  }

  const char *color_type_str(enum spng_color_type color_type)
  {
      switch(color_type)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L68317):**

  ```lm2
  image\libspng\spng_ctx_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:4949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4949)

  Source: [spng.h:444](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444) · [example.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_c6d7dccb26ef706d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_ctx_free](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444)

- [`image\stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L79602)

  Free return values of stb_include_xxx

  **Call shape [`stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L79602):**

  ```lm2
  image\stb\stb_include_free(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_include.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-108)

  Source: [stb_include.h:80](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L80) · [stb_include.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2fc037672ca2e91b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L79471)

  **Call shape [`stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L79471):**

  ```lm2
  image\stb\stb_leakcheck_calloc(input_nelem input_sz input_file input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_leakcheck.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-53)

  Source: [stb_leakcheck.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L158) · [stb_leakcheck.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a84a54298b712ddd).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L79525)

  **Call shape [`stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L79525):**

  ```lm2
  image\stb\stb_leakcheck_dumpmem()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [stb_leakcheck.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-128)

  Source: [stb_leakcheck.h:161](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3cbc31fd45903c4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L79534)

  **Call shape [`stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L79534):**

  ```lm2
  image\stb\stb_leakcheck_free(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_leakcheck.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-62)

  Source: [stb_leakcheck.h:160](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L160) · [stb_leakcheck.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c2ebc08b984b8042).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L79455)

  **Call shape [`stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L79455):**

  ```lm2
  image\stb\stb_leakcheck_malloc(input_sz input_file input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_leakcheck.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-38)

  Source: [stb_leakcheck.h:157](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L157) · [stb_leakcheck.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_07a8956af23d230e).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L78235)

  **Call shape [`stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L78235):**

  ```lm2
  image\stb\stb_leakcheck_realloc(input_ptr input_sz input_file input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_leakcheck.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-80)

  Source: [stb_leakcheck.h:159](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L159) · [stb_leakcheck.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe7effb7d0d8e951).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L79543)

  free the loaded image -- this is just free()

  **Call shape [`stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L79543):**

  ```lm2
  image\stb\stbi_image_free(input_retval_from_stbi_load)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1164)

  Source: [stb_image.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L532) · [stb_image.h:533](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9f0f827715e7044d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_image_free](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L533)

<a id="family-utilities-contexts"></a>
### Contexts and settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `lexer` | Active PNG, image or text-scanner context. |
| `alloc`, `callbacks`, `rw_func`, `user` | Allocator, image/stream callbacks and user data. |
| `in`, `insize`, `buf`, `len`, `file`, `input_stream`, `input_stream_end`, `store_length`, `string_store` | Input storage/stream and scanner work storage. The supplied bounds define the accessible range. |
| `option`, `flags`, `value`, `ancillary`, `critical`, `error` | Selected option, value and PNG-chunk error policy. |
| `w`, `h`, `width`, `height`, `ihdr`, `plte`, `profile`, `profile_size`, `row_info`, `info` | Image dimensions and descriptions of its header, palette, profile and current row. |
| `name`, `loc`, `offs`, `size`, `where` | Name, position and bounds of the element being queried or set. |

- [`image\bmp_create`](../../docs/core_catalog/bindings/image.lm2#L67133)

  Initialises bitmap ready for analysing the bitmap.

  **Result:** BMP_OK on success or appropriate error code.

  **Call shape [`bmp_create`](../../docs/core_catalog/bindings/image.lm2#L67133):**

  ```lm2
  image\libnsbmp\bmp_create(input_bmp input_callbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libnsbmp.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1215)

  Source: [libnsbmp.c:1213](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1213) · [libnsbmp.h:142](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_34ba4595c35d5d30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [Repository: libnsbmp: bmp_create](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L149)

- [`image\ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L67177)

  Initialises icon ready for analysing the icon

  **Result:** BMP_OK on success or appropriate error code.

  **Call shape [`ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L67177):**

  ```lm2
  image\libnsbmp\ico_collection_create(input_ico input_callbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libnsbmp.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1227)

  Source: [libnsbmp.c:1225](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1225) · [libnsbmp.h:151](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_f46fc262fa2a4665).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [Repository: libnsbmp: ico_collection_create](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L158)

- [`image\lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L72765)

  use this to clear the profile again after you filled it in

  **Call shape [`lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L72765):**

  ```lm2
  image\lodepng\lodepng_clear_icc(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3326)

  Source: [lodepng.h:789](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L789) · [lodepng.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L789)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_d39ce62e93cd2cf2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_clear_icc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L789)

- [`image\lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L72094)

  Calculate CRC32 of buffer

  **Call shape [`lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L72094):**

  ```lm2
  image\lodepng\lodepng_crc32(input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2650)

  Source: [lodepng.h:1111](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1111) · [lodepng.h:1112](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_4cc25f757019495a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_crc32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1112)

- [`image\lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L72789)

  init, cleanup and copy functions to use with this struct

  **Call shape [`lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L72789):**

  ```lm2
  image\lodepng\lodepng_info_init(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3357)

  Source: [lodepng.h:772](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L772) · [lodepng.h:773](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L773)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ba40e23a73f71ee1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_info_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L773)

- [`image\lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L72669)

  Read the PNG header, but not the actual data. This returns only the information that is in the IHDR chunk of the PNG, such as width, height and color type. The information is placed in the info_png field of the LodePNGState.

  **Call shape [`lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L72669):**

  ```lm2
  image\lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4403)

  Source: [lodepng.h:988](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L988) · [lodepng.h:993](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L993)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_3b6e607ec23b22e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_inspect](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L993)

- [`image\lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L72214)

  replaces if exists

  **Call shape [`lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L72214):**

  ```lm2
  image\lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3298)

  Source: [lodepng.h:787](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L787) · [lodepng.h:788](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L788)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a2bd5d6cc416f4a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_set_icc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L788)

- [`image\lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L72805)

  init, cleanup and copy functions to use with this struct

  **Upstream usage excerpt:**

  ```c
  unsigned width, height;
  unsigned char* png = 0;
  size_t pngsize;
  LodePNGState state;

  lodepng_state_init(&state);
  /*optionally customize the state*/

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

  **Call shape [`lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L72805):**

  ```lm2
  image\lodepng\lodepng_state_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation in original .cpp:** [lodepng.cpp:5644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5644)

  Source: [lodepng.h:971](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L971) · [lodepng.h:972](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L972)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_30e20f4112017807).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_state_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L972)

- [`image\njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L73217)

  njGetHeight: Return the height (in pixels) of the most recently decoded image. If njDecode() failed, the result of njGetHeight() is undefined.

  **Call shape [`njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L73217):**

  ```lm2
  image\nanojpeg\njGetHeight()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nanojpeg.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-912)

  Source: [nanojpeg.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L144) · [nanojpeg.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_37f50cffca86a3bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njGetImage`](../../docs/core_catalog/bindings/image.lm2#L73250)

  njGetImage: Returns the decoded image data. Returns a pointer to the most recently image. The memory layout it byte- oriented, top-down, without any padding between lines. Pixels of color images will be stored as three consecutive bytes for the red, green and blue channels. This data format is thus compatible with the PGM or PPM file formats and the OpenGL texture formats GL_LUMINANCE8 or GL_RGB8. If njDecode() failed, the result of njGetImage() is undefined.

  **Call shape [`njGetImage`](../../docs/core_catalog/bindings/image.lm2#L73250):**

  ```lm2
  image\nanojpeg\njGetImage()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nanojpeg.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-914)

  Source: [nanojpeg.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L153) · [nanojpeg.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_837502caa5cd4d3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L73231)

  njGetWidth: Return the width (in pixels) of the most recently decoded image. If njDecode() failed, the result of njGetWidth() is undefined.

  **Call shape [`njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L73231):**

  ```lm2
  image\nanojpeg\njGetWidth()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nanojpeg.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-911)

  Source: [nanojpeg.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L140) · [nanojpeg.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_ce856e10ad48ded1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njInit`](../../docs/core_catalog/bindings/image.lm2#L73266)

  njInit: Initialize NanoJPEG. For safety reasons, this should be called at least one time before using using any of the other NanoJPEG functions.

  **Call shape [`njInit`](../../docs/core_catalog/bindings/image.lm2#L73266):**

  ```lm2
  image\nanojpeg\njInit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nanojpeg.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-869)

  Source: [nanojpeg.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L127) · [nanojpeg.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_c0e83c8c0708b7a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L67615)

  **Upstream usage excerpt:**

  ```c
  int ret = 0;
  spng_ctx *ctx = NULL;
  struct spng_ihdr ihdr = {0}; /* zero-initialize to set valid defaults */

  /* Creating an encoder context requires a flag */
  ctx = spng_ctx_new(SPNG_CTX_ENCODER);

  /* Encode to internal buffer managed by the library */
  spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

  /* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

  /* Set image properties, this determines the destination image format */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L67615):**

  ```lm2
  image\libspng\spng_ctx_new(input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4878)

  Source: [spng.h:442](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442) · [example.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_392bf2aedb4d1f23).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_ctx_new](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442)

- [`image\spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L68285)

  **Call shape [`spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L68285):**

  ```lm2
  image\libspng\spng_ctx_new2(input_alloc input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:4891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4891)

  Source: [spng.h:443](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443) · [spng.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_88061e21f91406c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_ctx_new2](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443)

- [`image\spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67970)

  **Upstream usage excerpt:**

  ```c

  /* Set source PNG */
  spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

  struct spng_ihdr ihdr;
  ret = spng_get_ihdr(ctx, &ihdr);

  if(ret)
  {
      printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
      goto error;
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67970):**

  ```lm2
  image\libspng\spng_get_ihdr(input_ctx input_ihdr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5373)

  Source: [spng.h:484](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484) · [example.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4a54a57ee691bae0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484)

- [`image\spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L68209)

  **Call shape [`spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L68209):**

  ```lm2
  image\libspng\spng_get_image_limits(input_ctx input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5150)

  Source: [spng.h:453](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453) · [spng.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_cec89e3e64ed8afe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453)

- [`image\spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L67989)

  Official extensions

  **Call shape [`spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L67989):**

  ```lm2
  image\libspng\spng_get_offs(input_ctx input_offs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5586)

  Source: [spng.h:502](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L502) · [spng.h:503](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4215e13185174e81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)

- [`image\spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L67715)

  **Call shape [`spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L67715):**

  ```lm2
  image\libspng\spng_get_option(input_ctx input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5285)

  Source: [spng.h:461](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461) · [spng.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_628c2043a9864fdc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461)

- [`image\spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L68026)

  **Upstream usage excerpt:**

  ```c
         "filter method: %u\n"
         "interlace method: %u\n",
         ihdr.compression_method, ihdr.filter_method, ihdr.interlace_method);

  struct spng_plte plte = {0};
  ret = spng_get_plte(ctx, &plte);

  if(ret && ret != SPNG_ECHUNKAVAIL)
  {
      printf("spng_get_plte() error: %s\n", spng_strerror(ret));
      goto error;
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L68026):**

  ```lm2
  image\libspng\spng_get_plte(input_ctx input_plte)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5385)

  Source: [spng.h:485](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485) · [example.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ea9cdf54a47dfa65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485)

- [`image\spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67822)

  **Upstream usage excerpt:**

  ```c

  size_t png_size;
  void *png_buf = NULL;

  /* Get the internal buffer of the finished PNG */
  png_buf = spng_get_png_buffer(ctx, &png_size, &ret);

  if(png_buf == NULL)
  {
      printf("spng_get_png_buffer() error: %s\n", spng_strerror(ret));
  }

  /* User owns the buffer after a successful call */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67822):**

  ```lm2
  image\libspng\spng_get_png_buffer(input_ctx input_len input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5113)

  Source: [spng.h:450](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_c452e85c0ac33785).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450)

- [`image\spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L68045)

  Encode/decode

  **Upstream usage excerpt:**

  ```c

  struct spng_row_info row_info = {0};

  do
  {
      ret = spng_get_row_info(ctx, &row_info);
      if(ret) break;

      ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
  }
  while(!ret);

  if(ret != SPNG_EOI)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L68045):**

  ```lm2
  image\libspng\spng_get_row_info(input_ctx input_row_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4009)

  Source: [spng.h:473](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L473) · [spng.h:474](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_e04feba715e4063b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_row_info](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474)

- [`image\spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L67729)

  **Upstream usage excerpt:**

  ```c
      printf("spng_ctx_new() failed\n");
      goto error;
  }

  /* Ignore and don't calculate chunk CRC's */
  spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

  /* Set memory usage limits for storing standard and unknown chunks,
     this is important when reading untrusted files! */
  size_t limit = 1024 * 1024 * 64;
  spng_set_chunk_limits(ctx, limit, limit);

  /* Set source PNG */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L67729):**

  ```lm2
  image\libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5182)

  Source: [spng.h:458](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458) · [example.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_3dbde7db46bafc02).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_crc_action](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458)

- [`image\spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67976)

  **Upstream usage excerpt:**

  ```c
  ihdr.height = height;
  ihdr.color_type = color_type;
  ihdr.bit_depth = bit_depth;
  /* Valid color type, bit depth combinations: https://www.w3.org/TR/2003/REC-PNG-20031110/#table111 */

  spng_set_ihdr(ctx, &ihdr);

  /* When encoding fmt is the source format */
  /* SPNG_FMT_PNG is a special value that matches the format in ihdr */
  fmt = SPNG_FMT_PNG;

  /* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
  ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67976):**

  ```lm2
  image\libspng\spng_set_ihdr(input_ctx input_ihdr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5604)

  Source: [spng.h:507](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507) · [example.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_f0c3d40e83d63d10).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507)

- [`image\spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L68261)

  **Call shape [`spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L68261):**

  ```lm2
  image\libspng\spng_set_image_limits(input_ctx input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5138)

  Source: [spng.h:452](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452) · [spng.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_cce390d3e476e845).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452)

- [`image\spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L67996)

  Official extensions

  **Call shape [`spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L67996):**

  ```lm2
  image\libspng\spng_set_offs(input_ctx input_offs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:6011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6011)

  Source: [spng.h:525](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L525) · [spng.h:526](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_1faf385647f51d00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)

- [`image\spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L67701)

  **Upstream usage excerpt:**

  ```c

  /* Creating an encoder context requires a flag */
  ctx = spng_ctx_new(SPNG_CTX_ENCODER);

  /* Encode to internal buffer managed by the library */
  spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

  /* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

  /* Set image properties, this determines the destination image format */
  ihdr.width = width;
  ihdr.height = height;
  ihdr.color_type = color_type;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L67701):**

  ```lm2
  image\libspng\spng_set_option(input_ctx input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5198)

  Source: [spng.h:460](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460) · [example.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_9f4f202d67e4017f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460)

- [`image\spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L68032)

  **Call shape [`spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L68032):**

  ```lm2
  image\libspng\spng_set_plte(input_ctx input_plte)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5621)

  Source: [spng.h:508](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508) · [spng.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_67e9e850aeea4636).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508)

- [`image\spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67629)

  **Call shape [`spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67629):**

  ```lm2
  image\libspng\spng_set_png_buffer(input_ctx input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5048)

  Source: [spng.h:446](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446) · [spng.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_552c6bea3d2b8eb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446)

- [`image\spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L67755)

  **Upstream usage excerpt:**

  ```c
     this is important when reading untrusted files! */
  size_t limit = 1024 * 1024 * 64;
  spng_set_chunk_limits(ctx, limit, limit);

  /* Set source PNG */
  spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

  struct spng_ihdr ihdr;
  ret = spng_get_ihdr(ctx, &ihdr);

  if(ret)
  {
      printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

  **Call shape [`spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L67755):**

  ```lm2
  image\libspng\spng_set_png_file(input_ctx input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5104)

  Source: [spng.h:448](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448) · [example.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_134d31867d5e71c0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_png_file](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448)

- [`image\spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L67850)

  **Call shape [`spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L67850):**

  ```lm2
  image\libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spng.c:5068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5068)

  Source: [spng.h:447](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447) · [spng.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_e907cbd398cc104f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_png_stream](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447)

- [`image\spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L68294)

  **Call shape [`spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L68294):**

  ```lm2
  image\libspng\spng_version_string()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [spng.c:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6137)

  Source: [spng.h:531](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d9df1417cdd8fcdb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_version_string](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

- [`image\stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L78297)

  this function returns non-zero if a token is parsed, or 0 if at EOF Output: - lexer->token is the token ID, which is unicode code point for a single-char token, < 0 for a multichar or eof or error - lexer->real_number is a double constant value for CLEX_floatlit, or CLEX_intlit if STB_C_LEX_INTEGERS_AS_DOUBLES - lexer->int_number is an integer constant for CLEX_intlit if !STB_C_LEX_INTEGERS_AS_DOUBLES, or character for CLEX_charlit - lexer->string is a 0-terminated string for CLEX_dqstring or CLEX_sqstring or CLEX_id - lexer->string_len is the byte length of lexer->string

  **Call shape [`stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L78297):**

  ```lm2
  image\stb\stb_c_lexer_get_location(input_lexer input_where input_loc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_c_lexer.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-308)

  Source: [stb_c_lexer.h:164](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L164) · [stb_c_lexer.h:172](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4b76c15cc15e2fe9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L79629)

  this function initialize the 'lexer' structure Input: - input_stream points to the file to parse, loaded into memory - input_stream_end points to the end of the file, or NULL if you use 0-for-EOF - string_store is storage the lexer can use for storing parsed strings and identifiers - store_length is the length of that storage

  **Call shape [`stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L79629):**

  ```lm2
  image\stb\stb_c_lexer_get_token(input_lexer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_c_lexer.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-599)

  Source: [stb_c_lexer.h:151](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L151) · [stb_c_lexer.h:163](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1afa0594bb19df85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L78332)

  API function

  **Call shape [`stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L78332):**

  ```lm2
  image\stb\stb_c_lexer_init(input_lexer input_input_stream input_input_stream_end input_string_store input_store_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_c_lexer.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-298)

  Source: [stb_c_lexer.h:297](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L297) · [stb_c_lexer.h:150](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_66dcdec71640afa6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="example-capi_ce856e10ad48ded1"></a>
#### Example: `image\njGetWidth`

Read width 16 after successfully decoding a valid 16 by 8 baseline JPEG fixture.

```lm2
Examples:
    usage:
        return: int
        run:
            return: image\njGetWidth()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_graphics_nanojpeg\Examples\usage\run()
```

Conditions of this example:

- The fixture runs njInit and successfully decodes a complete 16x8 baseline JPEG before calling this no-argument getter.
- Isolate the global decoder from concurrent decode/done calls and release its buffers with njDone.

The check expects the native result: `16`.

[LMX example](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L43) · [LMX test](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L55)

Test execution status: `NOT_RUN`.

<a id="family-utilities-source"></a>
### Assembling text from included fragments

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `str`, `strs`, `count`, `filename` | Input text, fragment array and count, or source file. |
| `inject`, `path_to_includes`, `filename_for_line_directive` | Injected text, include-file directory and source name for line directives. |
| `error` | Error-message buffer. |

- [`image\stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L77406)

  Load the file 'filename' and do include-processing on the string therein. note that 'filename' is opened directly; 'path_to_includes' is not used. To free the return value, pass it to stb_include_free()

  **Call shape [`stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L77406):**

  ```lm2
  image\stb\stb_include_file(input_filename input_inject input_path_to_includes input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_include.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-361)

  Source: [stb_include.h:76](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L76) · [stb_include.h:78](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_10bb9e9335d8c255).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L77425)

  Do include-processing on the string 'str'. To free the return value, pass it to stb_include_free()

  **Call shape [`stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L77425):**

  ```lm2
  image\stb\stb_include_string(input_str input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_include.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-266)

  Source: [stb_include.h:70](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L70) · [stb_include.h:71](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c5643ba4d958ca38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L77650)

  Concatenate the strings 'strs' and do include-processing on the result. To free the return value, pass it to stb_include_free()

  **Call shape [`stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L77650):**

  ```lm2
  image\stb\stb_include_strings(input_strs input_count input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_include.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-342)

  Source: [stb_include.h:73](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L73) · [stb_include.h:74](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8d28245e2bee953e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="family-utilities-info"></a>
### Image format and icon selection

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `filename`, `f`, `buffer`, `len`, `clbk`, `user` | Image source: a file, bounded buffer or read callbacks with user data. |
| `x`, `y`, `comp` | Output width, height and channel count when reading image information. |
| `ico`, `width`, `height` | Icon container and desired dimensions for selecting an image. |

- [`image\ico_find`](../../docs/core_catalog/bindings/image.lm2#L67208)

  Finds the closest BMP within an ICO collection

  **Call shape [`ico_find`](../../docs/core_catalog/bindings/image.lm2#L67208):**

  ```lm2
  image\libnsbmp\ico_find(input_ico input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libnsbmp.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1352)

  Source: [libnsbmp.c:1351](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1351) · [libnsbmp.h:222](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_f7586062245cbde5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [Repository: libnsbmp: ico_find](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L232)

- [`image\stbi_info`](../../docs/core_catalog/bindings/image.lm2#L77666)

  **Call shape [`stbi_info`](../../docs/core_catalog/bindings/image.lm2#L77666):**

  ```lm2
  image\stb\stbi_info(input_filename input_x input_y input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7449)

  Source: [stb_image.h:564](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_924ba7fe92dcc409).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_info](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L564)

- [`image\stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L77187)

  **Call shape [`stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L77187):**

  ```lm2
  image\stb\stbi_info2(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7470)

  Source: [stb_image.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8ffb8d0cef572122).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_info2](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L553)

- [`image\stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78519)

  **Call shape [`stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78519):**

  ```lm2
  image\stb\stbi_info2_from_callbacks(input_clbk input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7542)

  Source: [stb_image.h:550](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ed6f87da2f145640).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_info2_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L550)

- [`image\stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L79567)

  **Call shape [`stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L79567):**

  ```lm2
  image\stb\stbi_info2_from_file(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7484)

  Source: [stb_image.h:554](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0965de590fb48fb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_info2_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L554)

- [`image\stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78624)

  **Call shape [`stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78624):**

  ```lm2
  image\stb\stbi_info2_from_memory(input_buffer input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7535)

  Source: [stb_image.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L549) · [stb_image.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_208e4a6c1cac3d19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_info2_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L549)

- [`image\stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78537)

  **Call shape [`stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78537):**

  ```lm2
  image\stb\stbi_info_from_callbacks(input_clbk input_user input_x input_y input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7525)

  Source: [stb_image.h:559](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9c7079c3f82437d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_info_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L559)

- [`image\stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L77848)

  **Call shape [`stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L77848):**

  ```lm2
  image\stb\stbi_info_from_file(input_f input_x input_y input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7459)

  Source: [stb_image.h:565](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_70315afc7cd80d80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_info_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L565)

- [`image\stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78643)

  get image dimensions & components without fully decoding (old api)

  **Call shape [`stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78643):**

  ```lm2
  image\stb\stbi_info_from_memory(input_buffer input_len input_x input_y input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7518)

  Source: [stb_image.h:557](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L557) · [stb_image.h:558](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_12797a4bed6a8c3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_info_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L558)

- [`image\stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L77173)

  **Call shape [`stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L77173):**

  ```lm2
  image\stb\stbi_is_16_bit(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7495)

  Source: [stb_image.h:566](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3889ece2565c1dea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_is_16_bit](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L566)

- [`image\stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78502)

  **Call shape [`stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78502):**

  ```lm2
  image\stb\stbi_is_16_bit_from_callbacks(input_clbk input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7558)

  Source: [stb_image.h:561](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d373e22fe50229ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_is_16_bit_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L561)

- [`image\stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L79553)

  **Call shape [`stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L79553):**

  ```lm2
  image\stb\stbi_is_16_bit_from_file(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7505)

  Source: [stb_image.h:567](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6360e5466c592f45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_is_16_bit_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L567)

- [`image\stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78607)

  **Call shape [`stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78607):**

  ```lm2
  image\stb\stbi_is_16_bit_from_memory(input_buffer input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:7549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7549)

  Source: [stb_image.h:560](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L560) · [stb_image.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8bff1819179428f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_is_16_bit_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L560)

- [`image\stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L77178)

  **Call shape [`stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L77178):**

  ```lm2
  image\stb\stbi_is_hdr(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1592)

  Source: [stb_image.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5957a98128561320).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_is_hdr](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L523)

- [`image\stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78508)

  **Call shape [`stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78508):**

  ```lm2
  image\stb\stbi_is_hdr_from_callbacks(input_clbk input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1619)

  Source: [stb_image.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8b9b91bed27dff0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_is_hdr_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L520)

- [`image\stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L79558)

  **Call shape [`stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L79558):**

  ```lm2
  image\stb\stbi_is_hdr_from_file(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1603)

  Source: [stb_image.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_aab5484293591037).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_is_hdr_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L524)

- [`image\stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78613)

  **Call shape [`stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78613):**

  ```lm2
  image\stb\stbi_is_hdr_from_memory(input_buffer input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_image.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1578)

  Source: [stb_image.h:521](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L521) · [stb_image.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8b38869fa315f23e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_is_hdr_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L521)

<a id="example-capi_f7586062245cbde5"></a>
#### Call template: `image\ico_find`

Select the exact 32 by 32 image from an analyzed ICO containing 16 by 16 and 32 by 32 images.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @image\libnsbmp\ico_collection: ico
        uint16_t: width
        uint16_t: height
        return: @image\libnsbmp\bmp_image
        run:
            return: image\ico_find(ico width height)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `ico` | Live ico_collection initialized with valid bitmap callbacks and successfully analyzed with ico_analyse on a complete two-image 16x16/32x32 ICO fixture. |
| `width` | `32` — Requested icon width. |
| `height` | `32` — Requested icon height. |

Conditions of this example:

- The returned bmp_image is borrowed from the collection; keep the ICO bytes and collection live and finalize the collection afterwards.

The check expects the native result: `!= NULL`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Project the selected bmp_image.width through its admitted layout. | `32` |
| Project the selected bmp_image.height through its admitted layout. | `32` |

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L63) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L90)

Test execution status: `NOT_RUN`.

<a id="family-utilities-keys"></a>
### String keys

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `n` | Number used to form test_<n>. The result uses shared function storage and is replaced by the next call. |

- [`image\strkey`](../../docs/core_catalog/bindings/image.lm2#L77329)

  **Call shape [`strkey`](../../docs/core_catalog/bindings/image.lm2#L77329):**

  ```lm2
  image\stb\strkey(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1672)

  Source: [stb_ds.h:1672](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L1672) · [stb_ds.h:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L1672)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_106a58ff7d7712fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

[All operator groups](../operators.en.md) · [Images](image.en.md)
