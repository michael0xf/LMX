# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73772) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2235) | PNG processing and DEFLATE decompression. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_libspng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64684) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68687) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70011) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_libwebp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L65726) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSBMP | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64197) | Analyze BMP and ICO data, select the closest icon size and decode through caller-supplied bitmap callbacks. |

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

- [`image.hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L74543)

  see docs above for description

  **Call shape [`hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L74543):**

  ```lm2
  image.stb\hexwave_change(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reflect is tested as 0 or non-zero
  peak_time is clamped to 0..1
  half_height is not clamped
  zero_wait is clamped to 0..1

  </details>

  **Implementation in header:** [stb_hexwave.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-287) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74531)

  Source: [stb_hexwave.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-242) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74531) · [stb_hexwave.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-249) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74531)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9ffe55bb7492a493).

  <a id="reading-method-capi_9ffe55bb7492a493"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L74553)

  user_buffer: pass in same parameter as passed to hexwave_init

  **Call shape [`hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L74553):**

  ```lm2
  image.stb\hexwave_create(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  **Implementation in header:** [stb_hexwave.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-297) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74531)

  Source: [stb_hexwave.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-239) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74531) · [stb_hexwave.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-241) · [LMX adapter: image.lm2:74531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74531)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_612c5e95808b5b36).

  <a id="reading-method-capi_612c5e95808b5b36"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L74466)

  buffer should be NULL or must be 4*(width*(oversample+1)*2 +

  **Call shape [`hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L74466):**

  ```lm2
  image.stb\hexwave_init(input_width input_oversample input_user_buffer)
  ```

  **Implementation in header:** [stb_hexwave.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-557) · [LMX adapter: image.lm2:74457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74457)

  Source: [stb_hexwave.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-556) · [LMX adapter: image.lm2:74457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74457) · [stb_hexwave.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-228) · [LMX adapter: image.lm2:74457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74457)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_bb1dbabe2b2e2978).

  <a id="reading-method-capi_bb1dbabe2b2e2978"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L76142)

  width: size of BLEP, from 4..64, larger is slower & more memory but less aliasing oversample: 2+, number of subsample positions, larger uses more memory but less noise 16*width*(oversample+1) bytes, must stay allocated as long as library is used technically it only needs: 8*( width * (oversample + 1)) + 8*((width * oversample) + 1) bytes

  **Call shape [`hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L76142):**

  ```lm2
  image.stb\hexwave_shutdown(input_user_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  width can be larger than 64 if you define STB_HEXWAVE_MAX_BLEP_LENGTH to a larger value

  </details>

  **Implementation in header:** [stb_hexwave.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-546) · [LMX adapter: image.lm2:76133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76133)

  Source: [stb_hexwave.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-229) · [LMX adapter: image.lm2:76133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76133) · [stb_hexwave.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-238) · [LMX adapter: image.lm2:76133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76133)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_91d4e43789850ccd).

  <a id="reading-method-capi_91d4e43789850ccd"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L74924)

  see docs

  **Call shape [`hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L74924):**

  ```lm2
  image.stb\hexwave_generate_samples(input_output input_num_samples input_hex input_freq)
  ```

  <a id="worked-capi_16f4cf6b52e69e2f"></a>
  **LMX example · `hexwave_generate_samples`**

  Count calls to `hexwave_generate_samples` while processing the next item.

  ```lm2
  if: hasItem
      image.stb\hexwave_generate_samples(output num_samples hex freq)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [stb_hexwave.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-418) · [LMX adapter: image.lm2:74912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74912)

  Source: [stb_hexwave.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-250) · [LMX adapter: image.lm2:74912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74912) · [stb_hexwave.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-252) · [LMX adapter: image.lm2:74912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74912)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_16f4cf6b52e69e2f).

  <a id="reading-method-capi_16f4cf6b52e69e2f"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

<a id="family-utilities-arithmetic"></a>
### Integer arithmetic and noise

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `value_to_be_divided`, `value_to_divide_by` | Dividend and divisor. floor/ceil/trunc suffixes select quotient rounding and the corresponding remainder. |

- [`image.stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L74013)

  **Call shape [`stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L74013):**

  ```lm2
  image.stb\stb_div_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Implementation in header:** [stb_divide.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-115) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  Source: [stb_divide.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-83) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6da1feb467611d74).

  <a id="reading-method-capi_6da1feb467611d74"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L74019)

  **Call shape [`stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L74019):**

  ```lm2
  image.stb\stb_div_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Implementation in header:** [stb_divide.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-106) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  Source: [stb_divide.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-82) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_39ab95dbb7d5c659).

  <a id="reading-method-capi_39ab95dbb7d5c659"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L74025)

  **Call shape [`stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L74025):**

  ```lm2
  image.stb\stb_div_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Implementation in header:** [stb_divide.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-101) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  Source: [stb_divide.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-81) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_39e65f8f6d8fb969).

  <a id="reading-method-capi_39e65f8f6d8fb969"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L74031)

  **Call shape [`stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L74031):**

  ```lm2
  image.stb\stb_mod_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  <a id="worked-capi_fb06337e95c622d7"></a>
  **LMX example · `stb_mod_eucl`**

  Compare the result of `stb_mod_eucl` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := image.stb\stb_mod_eucl(value_to_be_divided value_to_divide_by)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [stb_divide.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-138) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  Source: [stb_divide.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-86) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fb06337e95c622d7).

  <a id="reading-method-capi_fb06337e95c622d7"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L74037)

  **Call shape [`stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L74037):**

  ```lm2
  image.stb\stb_mod_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Implementation in header:** [stb_divide.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-129) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  Source: [stb_divide.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-85) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_cf6cf2931639ebc3).

  <a id="reading-method-capi_cf6cf2931639ebc3"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L74043)

  **Call shape [`stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L74043):**

  ```lm2
  image.stb\stb_mod_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Implementation in header:** [stb_divide.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-124) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  Source: [stb_divide.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-84) · [LMX adapter: image.lm2:74007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5b1fcd9f44886e77).

  <a id="reading-method-capi_5b1fcd9f44886e77"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

<a id="example-capi_6da1feb467611d74"></a>
#### LMX example · `stb_div_eucl`

Map index −7 into a ring of three slots. Euclidean division gives a remainder from zero up to but excluding the divisor.

```lm2
PositiveRemainder:
    return: int
    run:
        int:
            dividend := -7
            divisor := 3
            quotient := image.stb\stb_div_eucl(dividend divisor)
        return: dividend - quotient * divisor
```

The quotient is −3. Subtracting −3 × 3 from −7 yields slot 2.

[`stb_div_eucl`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6da1feb467611d74) · [Reference inputs](../../docs/core_catalog/bindings/base_stb.help.lm2#L55) · [Call check](../../docs/core_catalog/bindings/base_stb.help.lm2#L68)

**Practical examples**

- [Pack rectangles into a texture atlas](../../docs/core_catalog/bindings/help/base_stb.md#scenario-stb-pack-atlas)

<a id="family-utilities-errors"></a>
### Error messages

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `err` | Error code for spng_strerror. stbi_failure_reason takes no arguments and returns the decoder’s last failure description. |

- [`image.spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L64693)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L64693):**

  ```lm2
  image.libspng\spng_strerror(input_err)
  ```

  <a id="worked-capi_62a2bb3ea6e3219e"></a>
  **LMX example · `spng_strerror`**

  Save the address returned by `spng_strerror` and check it before accessing the data.

  ```lm2
  const: address :@char image.libspng\spng_strerror(err)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [spng.c:6041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6041)

  Source: [spng.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-530) · [LMX adapter: image.lm2:64688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64688) · [example.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_62a2bb3ea6e3219e).

  <a id="reading-method-capi_62a2bb3ea6e3219e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L76012)

  **Call shape [`stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L76012):**

  ```lm2
  image.stb\stbi_failure_reason()
  ```

  **Implementation in header:** [stb_image.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1033) · [LMX adapter: image.lm2:76001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76001)

  Source: [stb_image.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-530) · [LMX adapter: image.lm2:76001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76001)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9faf0fed717456d1).

  <a id="reading-method-capi_9faf0fed717456d1"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="family-utilities-memory"></a>
### Memory and cleanup

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `info` | Context or image description being finalized. |
| `p`, `ptr`, `img`, `retval_from_stbi_load` | Allocated storage to release through the matching library. |
| `size`, `sz`, `nelem` | Requested allocation size or element count. |
| `file`, `line` | Call-site information for allocation tracking. |

- [`image.WebPFree`](../../docs/core_catalog/bindings/image.lm2#L67992)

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

  Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPFree`](../../docs/core_catalog/bindings/image.lm2#L67992):**

  ```lm2
  image.libwebp\WebPFree(input_ptr)
  ```

  <a id="worked-capi_3cb9e938104f69fa"></a>
  **LMX example · `WebPFree`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      image.libwebp\WebPFree(ptr)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `WebPFree`.

  **C implementation:** [utils.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-230)

  Source: [types.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=en#line-86) · [LMX adapter: image.lm2:67987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67987) · [types.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=en#line-87) · [LMX adapter: image.lm2:67987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67987)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_3cb9e938104f69fa).

  <a id="reading-method-capi_3cb9e938104f69fa"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L68393)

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

  Example license — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Call shape [`WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L68393):**

  ```lm2
  image.libwebp\WebPMalloc(input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public API functions.

  </details>

  **C implementation:** [utils.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-226)

  Source: [utils.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=en#line-224) · [types.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=en#line-81) · [LMX adapter: image.lm2:68386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68386)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_07bd0548b060a900).

  <a id="reading-method-capi_07bd0548b060a900"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L64336)

  Finalise a BMP prior to destruction.

  **Call shape [`bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L64336):**

  ```lm2
  image.libnsbmp\bmp_finalise(input_bmp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1378)

  Source: [libnsbmp.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1377) · [libnsbmp.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-234) · [LMX adapter: image.lm2:64331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64331)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_ddb85dd0680666f7).

  <a id="reading-method-capi_ddb85dd0680666f7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2430)

  **Call shape [`cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2430):**

  ```lm2
  image.cute_png\cp_free_indexed_png(input_img)
  ```

  **Implementation in header:** [cute_png.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1544) · [LMX adapter: image.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2426)

  Source: [cute_png.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-183) · [LMX adapter: image.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2426)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_abf6533300e25000).

  <a id="reading-method-capi_abf6533300e25000"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2404)

  **Call shape [`cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2404):**

  ```lm2
  image.cute_png\cp_free_png(input_img)
  ```

  **Implementation in header:** [cute_png.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1352) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395)

  Source: [cute_png.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-172) · [LMX adapter: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_4f6ded70ef9f9e9e).

  <a id="reading-method-capi_4f6ded70ef9f9e9e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L64346)

  Finalise an ICO prior to destruction.

  **Call shape [`ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L64346):**

  ```lm2
  image.libnsbmp\ico_finalise(input_ico)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1390)

  Source: [libnsbmp.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1389) · [libnsbmp.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-241) · [LMX adapter: image.lm2:64341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64341)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_84657458d9a27d69).

  <a id="reading-method-capi_84657458d9a27d69"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69615)

  destructs the LodePNGInfo and brings it to invalid state, requiring lodepng_info_init again before reusing it

  **Call shape [`lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69615):**

  ```lm2
  image.lodepng\lodepng_info_cleanup(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3404)

  Source: [lodepng.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-774) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586) · [lodepng.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-775) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ca76d96009c1d12e).

  <a id="reading-method-capi_ca76d96009c1d12e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69631)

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

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L69631):**

  ```lm2
  image.lodepng\lodepng_state_cleanup(input_state)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5656)

  Source: [lodepng.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-973) · [LMX adapter: image.lm2:69626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69626) · [lodepng.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-974) · [LMX adapter: image.lm2:69626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69626)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_6d79e94d0697cc07).

  <a id="reading-method-capi_6d79e94d0697cc07"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.njDone`](../../docs/core_catalog/bindings/image.lm2#L70078)

  njDone: Uninitialize NanoJPEG. Resets NanoJPEG's internal state and frees all memory that has been allocated at run-time by NanoJPEG. It is still possible to decode another image after a njDone() call.

  **Call shape [`njDone`](../../docs/core_catalog/bindings/image.lm2#L70078):**

  ```lm2
  image.nanojpeg\njDone()
  ```

  **C implementation:** [nanojpeg.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-873)

  Source: [nanojpeg.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-167) · [nanojpeg.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-171)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_7ebc52cc054eafed).

  <a id="reading-method-capi_7ebc52cc054eafed"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L65400)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L65400):**

  ```lm2
  image.libspng\spng_ctx_free(input_ctx)
  ```

  **C implementation:** [spng.c:4949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4949)

  Source: [spng.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-444) · [LMX adapter: image.lm2:65396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65396) · [example.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-59)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_c6d7dccb26ef706d).

  <a id="reading-method-capi_c6d7dccb26ef706d"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L76128)

  Free return values of stb_include_xxx

  **Call shape [`stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L76128):**

  ```lm2
  image.stb\stb_include_free(input_p)
  ```

  **Implementation in header:** [stb_include.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-108) · [LMX adapter: image.lm2:76123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76123)

  Source: [stb_include.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-80) · [LMX adapter: image.lm2:76123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76123) · [stb_include.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-81) · [LMX adapter: image.lm2:76123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_2fc037672ca2e91b).

  <a id="reading-method-capi_2fc037672ca2e91b"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L75997)

  **Call shape [`stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L75997):**

  ```lm2
  image.stb\stb_leakcheck_calloc(input_nelem input_sz input_file input_line)
  ```

  **Implementation in header:** [stb_leakcheck.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-53) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987)

  Source: [stb_leakcheck.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-158) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987) · [stb_leakcheck.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-53) · [LMX adapter: image.lm2:75987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_a84a54298b712ddd).

  <a id="reading-method-capi_a84a54298b712ddd"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L76051)

  **Call shape [`stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L76051):**

  ```lm2
  image.stb\stb_leakcheck_dumpmem()
  ```

  **Implementation in header:** [stb_leakcheck.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-128) · [LMX adapter: image.lm2:76047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76047)

  Source: [stb_leakcheck.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-161) · [LMX adapter: image.lm2:76047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3cbc31fd45903c4e).

  <a id="reading-method-capi_3cbc31fd45903c4e"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L76060)

  **Call shape [`stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L76060):**

  ```lm2
  image.stb\stb_leakcheck_free(input_ptr)
  ```

  **Implementation in header:** [stb_leakcheck.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-62) · [LMX adapter: image.lm2:76056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76056)

  Source: [stb_leakcheck.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-160) · [LMX adapter: image.lm2:76056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76056) · [stb_leakcheck.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-62) · [LMX adapter: image.lm2:76056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76056)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c2ebc08b984b8042).

  <a id="reading-method-capi_c2ebc08b984b8042"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L75982)

  **Call shape [`stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L75982):**

  ```lm2
  image.stb\stb_leakcheck_malloc(input_sz input_file input_line)
  ```

  **Implementation in header:** [stb_leakcheck.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-38) · [LMX adapter: image.lm2:75973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75973)

  Source: [stb_leakcheck.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-157) · [LMX adapter: image.lm2:75973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75973) · [stb_leakcheck.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-38) · [LMX adapter: image.lm2:75973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_07a8956af23d230e).

  <a id="reading-method-capi_07a8956af23d230e"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L74845)

  **Call shape [`stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L74845):**

  ```lm2
  image.stb\stb_leakcheck_realloc(input_ptr input_sz input_file input_line)
  ```

  **Implementation in header:** [stb_leakcheck.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-80) · [LMX adapter: image.lm2:74834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74834)

  Source: [stb_leakcheck.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-159) · [LMX adapter: image.lm2:74834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74834) · [stb_leakcheck.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-80) · [LMX adapter: image.lm2:74834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74834)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_fe7effb7d0d8e951).

  <a id="reading-method-capi_fe7effb7d0d8e951"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L76069)

  free the loaded image -- this is just free()

  **Call shape [`stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L76069):**

  ```lm2
  image.stb\stbi_image_free(input_retval_from_stbi_load)
  ```

  **Implementation in header:** [stb_image.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1164) · [LMX adapter: image.lm2:76064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76064)

  Source: [stb_image.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-532) · [LMX adapter: image.lm2:76064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76064) · [stb_image.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-533) · [LMX adapter: image.lm2:76064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76064)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9f0f827715e7044d).

  <a id="reading-method-capi_9f0f827715e7044d"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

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

- [`image.bmp_create`](../../docs/core_catalog/bindings/image.lm2#L64240)

  Initialises bitmap ready for analysing the bitmap.

  **Result:** BMP_OK on success or appropriate error code.

  **Call shape [`bmp_create`](../../docs/core_catalog/bindings/image.lm2#L64240):**

  ```lm2
  image.libnsbmp\bmp_create(input_bmp input_callbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1215)

  Source: [libnsbmp.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1213) · [libnsbmp.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-142) · [LMX adapter: image.lm2:64231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64231)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_34ba4595c35d5d30).

  <a id="reading-method-capi_34ba4595c35d5d30"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L64285)

  Initialises icon ready for analysing the icon

  **Result:** BMP_OK on success or appropriate error code.

  **Call shape [`ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L64285):**

  ```lm2
  image.libnsbmp\ico_collection_create(input_ico input_callbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1227)

  Source: [libnsbmp.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1225) · [libnsbmp.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-151) · [LMX adapter: image.lm2:64276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64276)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_f46fc262fa2a4665).

  <a id="reading-method-capi_f46fc262fa2a4665"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L69597)

  use this to clear the profile again after you filled it in

  **Call shape [`lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L69597):**

  ```lm2
  image.lodepng\lodepng_clear_icc(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3326)

  Source: [lodepng.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-789) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586) · [lodepng.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-789) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_d39ce62e93cd2cf2).

  <a id="reading-method-capi_d39ce62e93cd2cf2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L68945)

  Calculate CRC32 of buffer

  **Call shape [`lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L68945):**

  ```lm2
  image.lodepng\lodepng_crc32(input_buf input_len)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2650)

  Source: [lodepng.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1111) · [LMX adapter: image.lm2:68937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68937) · [lodepng.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1112) · [LMX adapter: image.lm2:68937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-68937)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_4cc25f757019495a).

  <a id="reading-method-capi_4cc25f757019495a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L69621)

  init, cleanup and copy functions to use with this struct

  **Call shape [`lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L69621):**

  ```lm2
  image.lodepng\lodepng_info_init(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3357)

  Source: [lodepng.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-772) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586) · [lodepng.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-773) · [LMX adapter: image.lm2:69586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69586)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ba40e23a73f71ee1).

  <a id="reading-method-capi_ba40e23a73f71ee1"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L69502)

  Read the PNG header, but not the actual data. This returns only the information that is in the IHDR chunk of the PNG, such as width, height and color type. The information is placed in the info_png field of the LodePNGState.

  **Call shape [`lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L69502):**

  ```lm2
  image.lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4403)

  Source: [lodepng.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-988) · [LMX adapter: image.lm2:69488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69488) · [lodepng.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-993) · [LMX adapter: image.lm2:69488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69488)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_3b6e607ec23b22e4).

  <a id="reading-method-capi_3b6e607ec23b22e4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L69057)

  replaces if exists

  **Call shape [`lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L69057):**

  ```lm2
  image.lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3298)

  Source: [lodepng.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-787) · [LMX adapter: image.lm2:69045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69045) · [lodepng.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-788) · [LMX adapter: image.lm2:69045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69045)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_a2bd5d6cc416f4a3).

  <a id="reading-method-capi_a2bd5d6cc416f4a3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L69637)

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

  Pass input and output filenames as command arguments. Example license — zlib.

  **Call shape [`lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L69637):**

  ```lm2
  image.lodepng\lodepng_state_init(input_state)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:5644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5644)

  Source: [lodepng.h:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-971) · [LMX adapter: image.lm2:69626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69626) · [lodepng.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-972) · [LMX adapter: image.lm2:69626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-69626)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_30e20f4112017807).

  <a id="reading-method-capi_30e20f4112017807"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L70036)

  njGetHeight: Return the height (in pixels) of the most recently decoded image. If njDecode() failed, the result of njGetHeight() is undefined.

  **Call shape [`njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L70036):**

  ```lm2
  image.nanojpeg\njGetHeight()
  ```

  <a id="worked-capi_37f50cffca86a3bb"></a>
  **LMX example · `njGetHeight`**

  Compare the result of `njGetHeight` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := image.nanojpeg\njGetHeight(), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [nanojpeg.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-912)

  Source: [nanojpeg.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-144) · [nanojpeg.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-146)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_37f50cffca86a3bb).

  <a id="reading-method-capi_37f50cffca86a3bb"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.njGetImage`](../../docs/core_catalog/bindings/image.lm2#L70069)

  njGetImage: Returns the decoded image data. Returns a pointer to the most recently image. The memory layout it byte- oriented, top-down, without any padding between lines. Pixels of color images will be stored as three consecutive bytes for the red, green and blue channels. This data format is thus compatible with the PGM or PPM file formats and the OpenGL texture formats GL_LUMINANCE8 or GL_RGB8. If njDecode() failed, the result of njGetImage() is undefined.

  **Call shape [`njGetImage`](../../docs/core_catalog/bindings/image.lm2#L70069):**

  ```lm2
  image.nanojpeg\njGetImage()
  ```

  **C implementation:** [nanojpeg.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-914)

  Source: [nanojpeg.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-153) · [nanojpeg.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-160)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_837502caa5cd4d3b).

  <a id="reading-method-capi_837502caa5cd4d3b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L70050)

  njGetWidth: Return the width (in pixels) of the most recently decoded image. If njDecode() failed, the result of njGetWidth() is undefined.

  **Call shape [`njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L70050):**

  ```lm2
  image.nanojpeg\njGetWidth()
  ```

  **C implementation:** [nanojpeg.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-911)

  Source: [nanojpeg.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-140) · [nanojpeg.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_ce856e10ad48ded1).

  <a id="reading-method-capi_ce856e10ad48ded1"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.njInit`](../../docs/core_catalog/bindings/image.lm2#L70085)

  njInit: Initialize NanoJPEG. For safety reasons, this should be called at least one time before using using any of the other NanoJPEG functions.

  **Call shape [`njInit`](../../docs/core_catalog/bindings/image.lm2#L70085):**

  ```lm2
  image.nanojpeg\njInit()
  ```

  **C implementation:** [nanojpeg.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-869)

  Source: [nanojpeg.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-127) · [nanojpeg.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_c0e83c8c0708b7a8).

  <a id="reading-method-capi_c0e83c8c0708b7a8"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

  <a id="scenario-more_systems_jpeg_gray"></a>
  **Decode a grey JPEG image**

  Decode an 8 × 8 JPEG of constant intensity 128 from memory. A greyscale image produces one output byte per pixel.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_nanojpeg.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsJpegGray:
      return: int
      run:
          image.nanojpeg\njInit()
          standard.assert(image.nanojpeg\njDecode(@(more_systems_media.SystemsFixtures\jpeg[0]) length(more_systems_media.SystemsFixtures\jpeg)) = graphics_nanojpeg.NJ_OK())
          standard.assert(image.nanojpeg\njGetWidth() = 8 && image.nanojpeg\njGetHeight() = 8 && image.nanojpeg\njIsColor() = 0)
          standard.assert(image.nanojpeg\njGetImageSize() = 64)
          pixels :@uchar image.nanojpeg\njGetImage()
          standard.assert(pixels != 0)
          i :int 0
          while: i < 64
              standard.assert(pixels[i] = 128)
              i += 1
          image.nanojpeg\njDone()
          standard.puts("JPEG: 8x8 grey, all pixels = 128")
          return: 0
  ```

  The output contains 64 bytes, all equal to 128. Finishing releases the decoder’s internal image.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.lm3&lang=en&ref=main#line-1)

- [`image.spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L64702)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L64702):**

  ```lm2
  image.libspng\spng_ctx_new(input_flags)
  ```

  **C implementation:** [spng.c:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4878)

  Source: [spng.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-442) · [LMX adapter: image.lm2:64697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64697) · [example.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_392bf2aedb4d1f23).

  <a id="reading-method-capi_392bf2aedb4d1f23"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

  <a id="scenario-more_systems_spng_decode"></a>
  **Size a buffer and decode PNG with libspng**

  Attach a two-pixel PNG to a context and ask for the output size in RGBA8. The 8 in RGBA8 means eight bits per channel.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_libspng.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsSpngDecode:
      return: int
      run:
          context :@image.libspng\spng_ctx image.libspng\spng_ctx_new(0)
          standard.assert(context != 0)
          standard.assert(image.libspng\spng_set_png_buffer(context @(more_systems_media.SystemsFixtures\png[0]) length(more_systems_media.SystemsFixtures\png)) = 0)
          size :size_t 0
          standard.assert(image.libspng\spng_decoded_image_size(context graphics_libspng.SPNG_FMT_RGBA8() @size) = 0 && size = 8)
          pixels :[8]uchar
          expected :[]uchar [255 0 0 255 0 255 0 128]
          standard.assert(image.libspng\spng_decode_image(context @pixels[0] 8 graphics_libspng.SPNG_FMT_RGBA8() 0) = 0)
          standard.assert(standard.memcmp(@pixels[0] @expected[0] 8) = 0)
          image.libspng\spng_ctx_free(context)
          standard.puts("libspng: 8 RGBA bytes decoded")
          return: 0
  ```

  Eight output bytes are required. Decoding preserves the green pixel’s opacity and all other channels; the context is released separately from the application buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.lm3&lang=en&ref=main#line-1)

- [`image.spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L65368)

  **Call shape [`spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L65368):**

  ```lm2
  image.libspng\spng_ctx_new2(input_alloc input_flags)
  ```

  **C implementation:** [spng.c:4891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4891)

  Source: [spng.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-443) · [LMX adapter: image.lm2:65361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65361) · [spng.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-443) · [LMX adapter: image.lm2:65361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65361)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_88061e21f91406c0).

  <a id="reading-method-capi_88061e21f91406c0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L65055)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L65055):**

  ```lm2
  image.libspng\spng_get_ihdr(input_ctx input_ihdr)
  ```

  **C implementation:** [spng.c:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5373)

  Source: [spng.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-484) · [LMX adapter: image.lm2:65048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65048) · [example.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4a54a57ee691bae0).

  <a id="reading-method-capi_4a54a57ee691bae0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L65294)

  **Call shape [`spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L65294):**

  ```lm2
  image.libspng\spng_get_image_limits(input_ctx input_width input_height)
  ```

  **C implementation:** [spng.c:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5150)

  Source: [spng.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-453) · [LMX adapter: image.lm2:65286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65286) · [spng.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-453) · [LMX adapter: image.lm2:65286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65286)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_cec89e3e64ed8afe).

  <a id="reading-method-capi_cec89e3e64ed8afe"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L65074)

  Official extensions

  **Call shape [`spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L65074):**

  ```lm2
  image.libspng\spng_get_offs(input_ctx input_offs)
  ```

  **C implementation:** [spng.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5586)

  Source: [spng.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-502) · [LMX adapter: image.lm2:65066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65066) · [spng.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-503) · [LMX adapter: image.lm2:65066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65066)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_4215e13185174e81).

  <a id="reading-method-capi_4215e13185174e81"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L64801)

  **Call shape [`spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L64801):**

  ```lm2
  image.libspng\spng_get_option(input_ctx input_option input_value)
  ```

  **C implementation:** [spng.c:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5285)

  Source: [spng.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-461) · [LMX adapter: image.lm2:64792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64792) · [spng.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-461) · [LMX adapter: image.lm2:64792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64792)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_628c2043a9864fdc).

  <a id="reading-method-capi_628c2043a9864fdc"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L65111)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L65111):**

  ```lm2
  image.libspng\spng_get_plte(input_ctx input_plte)
  ```

  **C implementation:** [spng.c:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5385)

  Source: [spng.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-485) · [LMX adapter: image.lm2:65104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65104) · [example.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-140)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_ea9cdf54a47dfa65).

  <a id="reading-method-capi_ea9cdf54a47dfa65"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L64906)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L64906):**

  ```lm2
  image.libspng\spng_get_png_buffer(input_ctx input_len input_error)
  ```

  **C implementation:** [spng.c:5113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5113)

  Source: [spng.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-450) · [LMX adapter: image.lm2:64897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64897) · [example.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_c452e85c0ac33785).

  <a id="reading-method-capi_c452e85c0ac33785"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L65130)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L65130):**

  ```lm2
  image.libspng\spng_get_row_info(input_ctx input_row_info)
  ```

  **C implementation:** [spng.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4009)

  Source: [spng.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-473) · [LMX adapter: image.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65122) · [spng.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-474) · [LMX adapter: image.lm2:65122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65122)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_e04feba715e4063b).

  <a id="reading-method-capi_e04feba715e4063b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L64814)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L64814):**

  ```lm2
  image.libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
  ```

  **C implementation:** [spng.c:5182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5182)

  Source: [spng.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-458) · [LMX adapter: image.lm2:64806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64806) · [example.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_3dbde7db46bafc02).

  <a id="reading-method-capi_3dbde7db46bafc02"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L65061)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L65061):**

  ```lm2
  image.libspng\spng_set_ihdr(input_ctx input_ihdr)
  ```

  **C implementation:** [spng.c:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5604)

  Source: [spng.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-507) · [LMX adapter: image.lm2:65048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65048) · [example.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_f0c3d40e83d63d10).

  <a id="reading-method-capi_f0c3d40e83d63d10"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L65344)

  **Call shape [`spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L65344):**

  ```lm2
  image.libspng\spng_set_image_limits(input_ctx input_width input_height)
  ```

  **C implementation:** [spng.c:5138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5138)

  Source: [spng.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-452) · [LMX adapter: image.lm2:65336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65336) · [spng.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-452) · [LMX adapter: image.lm2:65336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65336)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_cce390d3e476e845).

  <a id="reading-method-capi_cce390d3e476e845"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L65081)

  Official extensions

  **Call shape [`spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L65081):**

  ```lm2
  image.libspng\spng_set_offs(input_ctx input_offs)
  ```

  **C implementation:** [spng.c:6011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6011)

  Source: [spng.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-525) · [LMX adapter: image.lm2:65066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65066) · [spng.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-526) · [LMX adapter: image.lm2:65066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65066)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_1faf385647f51d00).

  <a id="reading-method-capi_1faf385647f51d00"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L64787)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L64787):**

  ```lm2
  image.libspng\spng_set_option(input_ctx input_option input_value)
  ```

  **C implementation:** [spng.c:5198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5198)

  Source: [spng.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-460) · [LMX adapter: image.lm2:64778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64778) · [example.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_9f4f202d67e4017f).

  <a id="reading-method-capi_9f4f202d67e4017f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L65117)

  **Call shape [`spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L65117):**

  ```lm2
  image.libspng\spng_set_plte(input_ctx input_plte)
  ```

  **C implementation:** [spng.c:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5621)

  Source: [spng.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-508) · [LMX adapter: image.lm2:65104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65104) · [spng.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-508) · [LMX adapter: image.lm2:65104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65104)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_67e9e850aeea4636).

  <a id="reading-method-capi_67e9e850aeea4636"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L64716)

  **Call shape [`spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L64716):**

  ```lm2
  image.libspng\spng_set_png_buffer(input_ctx input_buf input_size)
  ```

  **C implementation:** [spng.c:5048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5048)

  Source: [spng.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-446) · [LMX adapter: image.lm2:64707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64707) · [spng.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-446) · [LMX adapter: image.lm2:64707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64707)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_552c6bea3d2b8eb0).

  <a id="reading-method-capi_552c6bea3d2b8eb0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L64840)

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

  Supply a PNG image. Example license — BSD-2-Clause.

  **Call shape [`spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L64840):**

  ```lm2
  image.libspng\spng_set_png_file(input_ctx input_file)
  ```

  **C implementation:** [spng.c:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5104)

  Source: [spng.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-448) · [LMX adapter: image.lm2:64833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64833) · [example.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_134d31867d5e71c0).

  <a id="reading-method-capi_134d31867d5e71c0"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L64933)

  **Call shape [`spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L64933):**

  ```lm2
  image.libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
  ```

  **C implementation:** [spng.c:5068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5068)

  Source: [spng.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-447) · [LMX adapter: image.lm2:64924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64924) · [spng.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-447) · [LMX adapter: image.lm2:64924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64924)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_e907cbd398cc104f).

  <a id="reading-method-capi_e907cbd398cc104f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L65377)

  **Call shape [`spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L65377):**

  ```lm2
  image.libspng\spng_version_string()
  ```

  **C implementation:** [spng.c:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6137)

  Source: [spng.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-531) · [LMX adapter: image.lm2:65372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-65372)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_libspng.md#method-capi_d9df1417cdd8fcdb).

  <a id="reading-method-capi_d9df1417cdd8fcdb"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L74907)

  this function returns non-zero if a token is parsed, or 0 if at EOF Output: - lexer->token is the token ID, which is unicode code point for a single-char token, < 0 for a multichar or eof or error - lexer->real_number is a double constant value for CLEX_floatlit, or CLEX_intlit if STB_C_LEX_INTEGERS_AS_DOUBLES - lexer->int_number is an integer constant for CLEX_intlit if !STB_C_LEX_INTEGERS_AS_DOUBLES, or character for CLEX_charlit - lexer->string is a 0-terminated string for CLEX_dqstring or CLEX_sqstring or CLEX_id - lexer->string_len is the byte length of lexer->string

  **Call shape [`stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L74907):**

  ```lm2
  image.stb\stb_c_lexer_get_location(input_lexer input_where input_loc)
  ```

  **Implementation in header:** [stb_c_lexer.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-308) · [LMX adapter: image.lm2:74895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74895)

  Source: [stb_c_lexer.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-164) · [LMX adapter: image.lm2:74895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74895) · [stb_c_lexer.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-172) · [LMX adapter: image.lm2:74895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74895)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4b76c15cc15e2fe9).

  <a id="reading-method-capi_4b76c15cc15e2fe9"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L76155)

  this function initialize the 'lexer' structure Input: - input_stream points to the file to parse, loaded into memory - input_stream_end points to the end of the file, or NULL if you use 0-for-EOF - string_store is storage the lexer can use for storing parsed strings and identifiers - store_length is the length of that storage

  **Call shape [`stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L76155):**

  ```lm2
  image.stb\stb_c_lexer_get_token(input_lexer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note, if input_stream_end is NULL, then the input string must be NUL-terminated,
  and it is legal to use STB_C_LEX_USE_STDLIB to parse numbers. If you want to use
  non-NULL input_stream_end, STB_C_LEX_USE_STDLIB must be set to N, otherwise the
  library will just return parse errors.

  </details>

  **Implementation in header:** [stb_c_lexer.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-599) · [LMX adapter: image.lm2:76147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76147)

  Source: [stb_c_lexer.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-151) · [LMX adapter: image.lm2:76147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76147) · [stb_c_lexer.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-163) · [LMX adapter: image.lm2:76147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1afa0594bb19df85).

  <a id="reading-method-capi_1afa0594bb19df85"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L74941)

  API function

  **Call shape [`stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L74941):**

  ```lm2
  image.stb\stb_c_lexer_init(input_lexer input_input_stream input_input_stream_end input_string_store input_store_length)
  ```

  **Implementation in header:** [stb_c_lexer.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-298) · [LMX adapter: image.lm2:74929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74929)

  Source: [stb_c_lexer.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-297) · [LMX adapter: image.lm2:74929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74929) · [stb_c_lexer.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-150) · [LMX adapter: image.lm2:74929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74929)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_66dcdec71640afa6).

  <a id="reading-method-capi_66dcdec71640afa6"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

<a id="example-capi_ce856e10ad48ded1"></a>
#### LMX example · `njGetWidth`

After `njInit`, decode a 16 × 8 JPEG successfully. Find the horizontal boundary between the two halves.

```lm2
ImageCentre:
    return: int
    run:
        width :int image.nanojpeg\njGetWidth()
        return: width / 2
```

The decoder reports a width of 16. The right half starts at zero-based column 8.

[`njGetWidth`](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_ce856e10ad48ded1) · [Reference inputs](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L43) · [Call check](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L55)

**Practical examples**

- [Decode a grey JPEG image](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#scenario-more_systems_jpeg_gray)

<a id="family-utilities-source"></a>
### Assembling text from included fragments

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `str`, `strs`, `count`, `filename` | Input text, fragment array and count, or source file. |
| `inject`, `path_to_includes`, `filename_for_line_directive` | Injected text, include-file directory and source name for line directives. |
| `error` | Error-message buffer. |

- [`image.stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L74074)

  Load the file 'filename' and do include-processing on the string therein. note that 'filename' is opened directly; 'path_to_includes' is not used. To free the return value, pass it to stb_include_free()

  **Call shape [`stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L74074):**

  ```lm2
  image.stb\stb_include_file(input_filename input_inject input_path_to_includes input_error)
  ```

  **Implementation in header:** [stb_include.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-361) · [LMX adapter: image.lm2:74063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74063)

  Source: [stb_include.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-76) · [LMX adapter: image.lm2:74063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74063) · [stb_include.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-78) · [LMX adapter: image.lm2:74063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74063)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_10bb9e9335d8c255).

  <a id="reading-method-capi_10bb9e9335d8c255"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L74090)

  Do include-processing on the string 'str'. To free the return value, pass it to stb_include_free()

  **Call shape [`stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L74090):**

  ```lm2
  image.stb\stb_include_string(input_str input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  <a id="worked-capi_c5643ba4d958ca38"></a>
  **LMX example · `stb_include_string`**

  Save the address returned by `stb_include_string` and check it before accessing the data.

  ```lm2
  address :@char image.stb\stb_include_string(str inject path_to_includes filename_for_line_directive givenError)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [stb_include.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-266) · [LMX adapter: image.lm2:74079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74079)

  Source: [stb_include.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-70) · [LMX adapter: image.lm2:74079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74079) · [stb_include.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-71) · [LMX adapter: image.lm2:74079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c5643ba4d958ca38).

  <a id="reading-method-capi_c5643ba4d958ca38"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`image.stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L74299)

  Concatenate the strings 'strs' and do include-processing on the result. To free the return value, pass it to stb_include_free()

  **Call shape [`stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L74299):**

  ```lm2
  image.stb\stb_include_strings(input_strs input_count input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  **Implementation in header:** [stb_include.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-342) · [LMX adapter: image.lm2:74284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74284)

  Source: [stb_include.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-73) · [LMX adapter: image.lm2:74284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74284) · [stb_include.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-74) · [LMX adapter: image.lm2:74284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74284)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8d28245e2bee953e).

  <a id="reading-method-capi_8d28245e2bee953e"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

<a id="family-utilities-info"></a>
### Image format and icon selection

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `filename`, `f`, `buffer`, `len`, `clbk`, `user` | Image source: a file, bounded buffer or read callbacks with user data. |
| `x`, `y`, `comp` | Output width, height and channel count when reading image information. |
| `ico`, `width`, `height` | Icon container and desired dimensions for selecting an image. |

- [`image.ico_find`](../../docs/core_catalog/bindings/image.lm2#L64315)

  Finds the closest BMP within an ICO collection

  **Call shape [`ico_find`](../../docs/core_catalog/bindings/image.lm2#L64315):**

  ```lm2
  image.libnsbmp\ico_find(input_ico input_width input_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function finds the BMP with dimensions as close to a specified set
  as possible from the images in the collection.

  exported interface documented in libnsbmp.h

  </details>

  **C implementation:** [libnsbmp.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1352)

  Source: [libnsbmp.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1351) · [libnsbmp.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-222) · [LMX adapter: image.lm2:64306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-64306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_f7586062245cbde5).

  <a id="reading-method-capi_f7586062245cbde5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_info`](../../docs/core_catalog/bindings/image.lm2#L74313)

  **Call shape [`stbi_info`](../../docs/core_catalog/bindings/image.lm2#L74313):**

  ```lm2
  image.stb\stbi_info(input_filename input_x input_y input_comp)
  ```

  **Implementation in header:** [stb_image.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7449) · [LMX adapter: image.lm2:74304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74304)

  Source: [stb_image.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-564) · [LMX adapter: image.lm2:74304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74304)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_924ba7fe92dcc409).

  <a id="reading-method-capi_924ba7fe92dcc409"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L73885)

  **Call shape [`stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L73885):**

  ```lm2
  image.stb\stbi_info2(input_filename)
  ```

  **Implementation in header:** [stb_image.h:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7470) · [LMX adapter: image.lm2:73880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73880)

  Source: [stb_image.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-553) · [LMX adapter: image.lm2:73880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73880)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8ffb8d0cef572122).

  <a id="reading-method-capi_8ffb8d0cef572122"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75113)

  **Call shape [`stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75113):**

  ```lm2
  image.stb\stbi_info2_from_callbacks(input_clbk input_user)
  ```

  **Implementation in header:** [stb_image.h:7542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7542) · [LMX adapter: image.lm2:75106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75106)

  Source: [stb_image.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-550) · [LMX adapter: image.lm2:75106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_ed6f87da2f145640).

  <a id="reading-method-capi_ed6f87da2f145640"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L76093)

  **Call shape [`stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L76093):**

  ```lm2
  image.stb\stbi_info2_from_file(input_f)
  ```

  **Implementation in header:** [stb_image.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7484) · [LMX adapter: image.lm2:76088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76088)

  Source: [stb_image.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-554) · [LMX adapter: image.lm2:76088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76088)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0965de590fb48fb2).

  <a id="reading-method-capi_0965de590fb48fb2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75210)

  **Call shape [`stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75210):**

  ```lm2
  image.stb\stbi_info2_from_memory(input_buffer input_len)
  ```

  **Implementation in header:** [stb_image.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7535) · [LMX adapter: image.lm2:75203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75203)

  Source: [stb_image.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-549) · [LMX adapter: image.lm2:75203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75203) · [stb_image.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-549) · [LMX adapter: image.lm2:75203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_208e4a6c1cac3d19).

  <a id="reading-method-capi_208e4a6c1cac3d19"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75129)

  **Call shape [`stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75129):**

  ```lm2
  image.stb\stbi_info_from_callbacks(input_clbk input_user input_x input_y input_comp)
  ```

  **Implementation in header:** [stb_image.h:7525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7525) · [LMX adapter: image.lm2:75118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75118)

  Source: [stb_image.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-559) · [LMX adapter: image.lm2:75118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9c7079c3f82437d7).

  <a id="reading-method-capi_9c7079c3f82437d7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L74480)

  **Call shape [`stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L74480):**

  ```lm2
  image.stb\stbi_info_from_file(input_f input_x input_y input_comp)
  ```

  **Implementation in header:** [stb_image.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7459) · [LMX adapter: image.lm2:74471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74471)

  Source: [stb_image.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-565) · [LMX adapter: image.lm2:74471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-74471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_70315afc7cd80d80).

  <a id="reading-method-capi_70315afc7cd80d80"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75227)

  get image dimensions & components without fully decoding (old api)

  **Call shape [`stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75227):**

  ```lm2
  image.stb\stbi_info_from_memory(input_buffer input_len input_x input_y input_comp)
  ```

  **Implementation in header:** [stb_image.h:7518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7518) · [LMX adapter: image.lm2:75215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75215)

  Source: [stb_image.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-557) · [LMX adapter: image.lm2:75215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75215) · [stb_image.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-558) · [LMX adapter: image.lm2:75215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_12797a4bed6a8c3c).

  <a id="reading-method-capi_12797a4bed6a8c3c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L73871)

  **Call shape [`stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L73871):**

  ```lm2
  image.stb\stbi_is_16_bit(input_filename)
  ```

  **Implementation in header:** [stb_image.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7495) · [LMX adapter: image.lm2:73866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73866)

  Source: [stb_image.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-566) · [LMX adapter: image.lm2:73866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73866)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_3889ece2565c1dea).

  <a id="reading-method-capi_3889ece2565c1dea"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75096)

  **Call shape [`stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75096):**

  ```lm2
  image.stb\stbi_is_16_bit_from_callbacks(input_clbk input_user)
  ```

  **Implementation in header:** [stb_image.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7558) · [LMX adapter: image.lm2:75089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75089)

  Source: [stb_image.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-561) · [LMX adapter: image.lm2:75089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_d373e22fe50229ee).

  <a id="reading-method-capi_d373e22fe50229ee"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L76079)

  **Call shape [`stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L76079):**

  ```lm2
  image.stb\stbi_is_16_bit_from_file(input_f)
  ```

  **Implementation in header:** [stb_image.h:7505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7505) · [LMX adapter: image.lm2:76074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76074)

  Source: [stb_image.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-567) · [LMX adapter: image.lm2:76074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76074)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6360e5466c592f45).

  <a id="reading-method-capi_6360e5466c592f45"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75193)

  **Call shape [`stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75193):**

  ```lm2
  image.stb\stbi_is_16_bit_from_memory(input_buffer input_len)
  ```

  **Implementation in header:** [stb_image.h:7549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7549) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75186)

  Source: [stb_image.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-560) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75186) · [stb_image.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-560) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8bff1819179428f3).

  <a id="reading-method-capi_8bff1819179428f3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L73876)

  **Call shape [`stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L73876):**

  ```lm2
  image.stb\stbi_is_hdr(input_filename)
  ```

  <a id="worked-capi_5957a98128561320"></a>
  **LMX example · `stbi_is_hdr`**

  Record the answer from `stbi_is_hdr` and count true results.

  ```lm2
  int:
      matches := 0, flag := image.stb\stbi_is_hdr(filename)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [stb_image.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1592) · [LMX adapter: image.lm2:73866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73866)

  Source: [stb_image.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-523) · [LMX adapter: image.lm2:73866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73866)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5957a98128561320).

  <a id="reading-method-capi_5957a98128561320"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75102)

  **Call shape [`stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L75102):**

  ```lm2
  image.stb\stbi_is_hdr_from_callbacks(input_clbk input_user)
  ```

  **Implementation in header:** [stb_image.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1619) · [LMX adapter: image.lm2:75089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75089)

  Source: [stb_image.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-520) · [LMX adapter: image.lm2:75089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75089)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8b9b91bed27dff0c).

  <a id="reading-method-capi_8b9b91bed27dff0c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L76084)

  **Call shape [`stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L76084):**

  ```lm2
  image.stb\stbi_is_hdr_from_file(input_f)
  ```

  **Implementation in header:** [stb_image.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1603) · [LMX adapter: image.lm2:76074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76074)

  Source: [stb_image.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-524) · [LMX adapter: image.lm2:76074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76074)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_aab5484293591037).

  <a id="reading-method-capi_aab5484293591037"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75199)

  **Call shape [`stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L75199):**

  ```lm2
  image.stb\stbi_is_hdr_from_memory(input_buffer input_len)
  ```

  **Implementation in header:** [stb_image.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1578) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75186)

  Source: [stb_image.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-521) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75186) · [stb_image.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-521) · [LMX adapter: image.lm2:75186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_8b38869fa315f23e).

  <a id="reading-method-capi_8b38869fa315f23e"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

<a id="example-capi_f7586062245cbde5"></a>
#### LMX example · `ico_find`

An ICO collection contains images at 16 × 16 and 32 × 32. Select the icon for a 32 × 32 area.

```lm2
SelectIcon:
    icons :@image.libnsbmp\ico_collection
    return: @image.libnsbmp\bmp_image
    run:
        uint16_t:
            width := 32, height := 32
        return: image.libnsbmp\ico_find(icons width height)
```

The result points to the matching image in the collection. Keep the collection and source bytes alive while using the icon.

[`ico_find`](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#method-capi_f7586062245cbde5) · [Reference inputs](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L62) · [Call check](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L88)

**Practical examples**

- [Decode a BMP pixel to RGBA](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.md#scenario-more_data_nsbmp_pixel)

<a id="family-utilities-keys"></a>
### String keys

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `n` | Number used to form test_<n>. The result uses shared function storage and is replaced by the next call. |

- [`image.strkey`](../../docs/core_catalog/bindings/image.lm2#L74003)

  **Call shape [`strkey`](../../docs/core_catalog/bindings/image.lm2#L74003):**

  ```lm2
  image.stb\strkey(input_n)
  ```

  <a id="worked-capi_106a58ff7d7712fd"></a>
  **LMX example · `strkey`**

  Save the address returned by `strkey` and check it before accessing the data.

  ```lm2
  address :@char image.stb\strkey(n)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1672) · [LMX adapter: image.lm2:73998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73998)

  Source: [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1672) · [LMX adapter: image.lm2:73998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73998) · [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1672) · [LMX adapter: image.lm2:73998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-73998)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_106a58ff7d7712fd).

  <a id="reading-method-capi_106a58ff7d7712fd"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

[All operator groups](../operators.en.md) · [Images](image.en.md)
