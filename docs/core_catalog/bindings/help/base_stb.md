# base:stb — method reference

Pinned source version: `snapshot 6b5799bae8a1`. License: MIT OR public-domain dedication; оба варианта сохранены.

<a id="example"></a>
## LMX example · `stb_div_eucl`

Map index −7 into a ring of three slots. Euclidean division gives a remainder from zero up to but excluding the divisor.

```lm2
PositiveRemainder:
    return: int
    run:
        int:
            dividend := -7
            divisor := 3
            quotient := image\stb\stb_div_eucl(dividend divisor)
        return: dividend - quotient * divisor
```

The quotient is −3. Subtracting −3 × 3 from −7 yields slot 2.

[`stb_div_eucl`](#method-capi_6da1feb467611d74)

## Practical examples

- [Pack rectangles into a texture atlas](#scenario-stb-pack-atlas)

## Function examples

[`hexwave_generate_samples`](#worked-capi_16f4cf6b52e69e2f) · [`stb_include_string`](#worked-capi_c5643ba4d958ca38) · [`stb_mod_eucl`](#worked-capi_fb06337e95c622d7) · [`stb_perlin_turbulence_noise3`](#worked-capi_8740dbae905613df)

[`stbcc_grid_sizeof`](#worked-capi_f4f68748e9e2c5b4) · [`stbhw_get_template_size`](#worked-capi_0853a51ca9ccf512) · [`stbi_is_hdr`](#worked-capi_5957a98128561320) · [`stbi_zlib_decode_malloc_guesssize`](#worked-capi_ea955e0063a4c42e)

[`stbir_build_samplers`](#worked-capi_3af6b0963c29cc16) · [`stbir_resize_extended`](#worked-capi_e256e4651278c9a2) · [`stbiw_convert_wchar_to_utf8`](#worked-capi_75c40c0af4d9dd45) · [`stbrp_setup_heuristic`](#worked-capi_00aefcbf38860088)

[`stbte_set_sidewidths`](#worked-capi_eeac7db476c9d225) · [`stbtt_GetKerningTableLength`](#worked-capi_188da48024c3241a) · [`stbtt_GetNumberOfFonts`](#worked-capi_2b0769f198608214) · [`stbtt_PackEnd`](#worked-capi_f5a045ed7289a027)

[`stbvox_get_bounds`](#worked-capi_cb83e165e06122e7) · [`stbvox_get_buffer_size_per_quad`](#worked-capi_cad5b81aac518059) · [`strkey`](#worked-capi_106a58ff7d7712fd)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_9ffe55bb7492a493"></a>
## `hexwave_change`

see docs above for description

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hex` | `@HexWave` | Hexwave oscillator state whose waveform is generated or configured. † |
| `reflect` | `int` | Whether the waveform uses the reflected half-cycle shape. † |
| `peak_time` | `float` | Position of the peak within the waveform half-cycle. † |
| `half_height` | `float` | Waveform height at the half-cycle boundary. † |
| `zero_wait` | `float` | Fraction of the waveform cycle spent waiting at zero. † |

**LMX result type:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_change ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )
```

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape [`hexwave_change`](../image.lm2#L76565):**

```lm2
image\stb\hexwave_change(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
```

<details>
<summary>Details from the library documentation</summary>

reflect is tested as 0 or non-zero
peak_time is clamped to 0..1
half_height is not clamped
zero_wait is clamped to 0..1

</details>

**Implementation in header:** [stb_hexwave.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-287) · [LMX adapter: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76553)

Source: [stb_hexwave.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-242) · [LMX adapter: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76553) · [stb_hexwave.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-249) · [LMX adapter: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76553) · [stb_hexwave.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-249) · [LMX adapter: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76553)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_612c5e95808b5b36"></a>
## `hexwave_create`

user_buffer: pass in same parameter as passed to hexwave_init

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hex` | `@HexWave` | Hexwave oscillator state whose waveform is generated or configured. † |
| `reflect` | `int` | Whether the waveform uses the reflected half-cycle shape. † |
| `peak_time` | `float` | Position of the peak within the waveform half-cycle. † |
| `half_height` | `float` | Waveform height at the half-cycle boundary. † |
| `zero_wait` | `float` | Fraction of the waveform cycle spent waiting at zero. † |

**LMX result type:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_create ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )
```

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape [`hexwave_create`](../image.lm2#L76575):**

```lm2
image\stb\hexwave_create(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
```

**Implementation in header:** [stb_hexwave.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-297) · [LMX adapter: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76553)

Source: [stb_hexwave.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-239) · [LMX adapter: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76553) · [stb_hexwave.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-241) · [LMX adapter: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76553) · [stb_hexwave.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-241) · [LMX adapter: image.lm2:76553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76553)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_16f4cf6b52e69e2f"></a>
## `hexwave_generate_samples`

see docs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output` | `@float` | Storage for the result produced by the operation. † |
| `num_samples` | `int` | Number of audio samples to generate. † |
| `hex` | `@HexWave` | Hexwave oscillator state whose waveform is generated or configured. † |
| `freq` | `float` | Oscillator frequency divided by the audio sample rate. † |

**LMX result type:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_generate_samples ( float * output , int num_samples , HexWave * hex , float freq )
```

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape [`hexwave_generate_samples`](../image.lm2#L76946):**

```lm2
image\stb\hexwave_generate_samples(input_output input_num_samples input_hex input_freq)
```

<a id="worked-capi_16f4cf6b52e69e2f"></a>
**LMX example · `hexwave_generate_samples`**

Count calls to `hexwave_generate_samples` while processing the next item.

```lm2
if: hasItem
    image\stb\hexwave_generate_samples(output num_samples hex freq)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [stb_hexwave.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-418) · [LMX adapter: image.lm2:76934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76934)

Source: [stb_hexwave.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-250) · [LMX adapter: image.lm2:76934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76934) · [stb_hexwave.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-252) · [LMX adapter: image.lm2:76934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76934) · [stb_hexwave.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-252) · [LMX adapter: image.lm2:76934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76934)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_bb1dbabe2b2e2978"></a>
## `hexwave_init`

buffer should be NULL or must be 4*(width*(oversample+1)*2 +

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `int` | Width of the antialiasing correction table. † |
| `oversample` | `int` | Number of subsample positions used to build the correction tables. † |
| `user_buffer` | `@float` | Optional caller-supplied storage for the oscillator correction tables. † |

**LMX result type:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_init ( int width , int oversample , float * user_buffer )
```

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape [`hexwave_init`](../image.lm2#L76488):**

```lm2
image\stb\hexwave_init(input_width input_oversample input_user_buffer)
```

**Implementation in header:** [stb_hexwave.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-557) · [LMX adapter: image.lm2:76479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76479)

Source: [stb_hexwave.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-556) · [LMX adapter: image.lm2:76479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76479) · [stb_hexwave.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-228) · [LMX adapter: image.lm2:76479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76479) · [stb_hexwave.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-228) · [LMX adapter: image.lm2:76479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_91d4e43789850ccd"></a>
## `hexwave_shutdown`

width: size of BLEP, from 4..64, larger is slower & more memory but less aliasing oversample: 2+, number of subsample positions, larger uses more memory but less noise 16*width*(oversample+1) bytes, must stay allocated as long as library is used technically it only needs: 8*( width * (oversample + 1)) + 8*((width * oversample) + 1) bytes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `user_buffer` | `@float` | optional, if provided the library will perform no allocations. |

**LMX result type:** `STB_HEXWAVE_DEF_void`.

```c
STB_HEXWAVE_DEF void hexwave_shutdown ( float * user_buffer )
```

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape [`hexwave_shutdown`](../image.lm2#L78164):**

```lm2
image\stb\hexwave_shutdown(input_user_buffer)
```

<details>
<summary>Details from the library documentation</summary>

width can be larger than 64 if you define STB_HEXWAVE_MAX_BLEP_LENGTH to a larger value

</details>

**Implementation in header:** [stb_hexwave.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-546) · [LMX adapter: image.lm2:78155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78155)

Source: [stb_hexwave.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-229) · [LMX adapter: image.lm2:78155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78155) · [stb_hexwave.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=en#line-238) · [LMX adapter: image.lm2:78155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78155)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4b76c15cc15e2fe9"></a>
## `stb_c_lexer_get_location`

this function returns non-zero if a token is parsed, or 0 if at EOF Output: - lexer->token is the token ID, which is unicode code point for a single-char token, < 0 for a multichar or eof or error - lexer->real_number is a double constant value for CLEX_floatlit, or CLEX_intlit if STB_C_LEX_INTEGERS_AS_DOUBLES - lexer->int_number is an integer constant for CLEX_intlit if !STB_C_LEX_INTEGERS_AS_DOUBLES, or character for CLEX_charlit - lexer->string is a 0-terminated string for CLEX_dqstring or CLEX_sqstring or CLEX_id - lexer->string_len is the byte length of lexer->string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lexer` | `const: @stb_lexer` | C lexer state containing the current token and input positions. † |
| `where` | `const: @char` | Input position for which source location is requested. † |
| `loc` | `@stb_lex_location` | Result structure receiving source line and column information. † |

```c
extern void stb_c_lexer_get_location ( const stb_lexer * lexer , const char * where , stb_lex_location * loc )
```

**Native result:** `void`.

**Call shape [`stb_c_lexer_get_location`](../image.lm2#L76929):**

```lm2
image\stb\stb_c_lexer_get_location(input_lexer input_where input_loc)
```

**Implementation in header:** [stb_c_lexer.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-308) · [LMX adapter: image.lm2:76917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76917)

Source: [stb_c_lexer.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-164) · [LMX adapter: image.lm2:76917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76917) · [stb_c_lexer.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-172) · [LMX adapter: image.lm2:76917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76917) · [stb_c_lexer.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-172) · [LMX adapter: image.lm2:76917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76917)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1afa0594bb19df85"></a>
## `stb_c_lexer_get_token`

this function initialize the 'lexer' structure Input: - input_stream points to the file to parse, loaded into memory - input_stream_end points to the end of the file, or NULL if you use 0-for-EOF - string_store is storage the lexer can use for storing parsed strings and identifiers - store_length is the length of that storage

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lexer` | `@stb_lexer` | C lexer state containing the current token and input positions. † |

**LMX result type:** `int`.

```c
extern int stb_c_lexer_get_token ( stb_lexer * lexer )
```

**Native result:** `int`.

**Call shape [`stb_c_lexer_get_token`](../image.lm2#L78177):**

```lm2
image\stb\stb_c_lexer_get_token(input_lexer)
```

<details>
<summary>Details from the library documentation</summary>

Note, if input_stream_end is NULL, then the input string must be NUL-terminated,
and it is legal to use STB_C_LEX_USE_STDLIB to parse numbers. If you want to use
non-NULL input_stream_end, STB_C_LEX_USE_STDLIB must be set to N, otherwise the
library will just return parse errors.

</details>

**Implementation in header:** [stb_c_lexer.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-599) · [LMX adapter: image.lm2:78169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78169)

Source: [stb_c_lexer.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-151) · [LMX adapter: image.lm2:78169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78169) · [stb_c_lexer.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-163) · [LMX adapter: image.lm2:78169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78169) · [stb_c_lexer.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-163) · [LMX adapter: image.lm2:78169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78169)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_66dcdec71640afa6"></a>
## `stb_c_lexer_init`

API function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lexer` | `@stb_lexer` | C lexer state containing the current token and input positions. † |
| `input_stream` | `const: @char` | Start of the C source input to tokenize. † |
| `input_stream_end` | `const: @char` | End of the C source input range. † |
| `string_store` | `@char` | Working buffer for token strings. † |
| `store_length` | `int` | Capacity of the token-string working buffer. † |

```c
extern void stb_c_lexer_init ( stb_lexer * lexer , const char * input_stream , const char * input_stream_end , char * string_store , int store_length )
```

**Native result:** `void`.

**Call shape [`stb_c_lexer_init`](../image.lm2#L76963):**

```lm2
image\stb\stb_c_lexer_init(input_lexer input_input_stream input_input_stream_end input_string_store input_store_length)
```

**Implementation in header:** [stb_c_lexer.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-298) · [LMX adapter: image.lm2:76951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76951)

Source: [stb_c_lexer.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-297) · [LMX adapter: image.lm2:76951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76951) · [stb_c_lexer.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-150) · [LMX adapter: image.lm2:76951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76951) · [stb_c_lexer.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=en#line-150) · [LMX adapter: image.lm2:76951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76951)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_53676c15ead4d085"></a>
## `stb_compress_bc4_block`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | Destination storage for the operation result. † |
| `src_r_one_byte_per_pixel` | `const: @uchar` | Source block with one red-channel byte per pixel for BC4 compression. † |

**LMX result type:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_bc4_block ( unsigned char * dest , const unsigned char * src_r_one_byte_per_pixel )
```

**Native result:** `STBDDEF void`.

**Call shape [`stb_compress_bc4_block`](../image.lm2#L77962):**

```lm2
image\stb\stb_compress_bc4_block(input_dest input_src_r_one_byte_per_pixel)
```

**Implementation in header:** [stb_dxt.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-619) · [LMX adapter: image.lm2:77954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77954)

Source: [stb_dxt.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-60) · [LMX adapter: image.lm2:77954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77954) · [stb_dxt.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-60) · [LMX adapter: image.lm2:77954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77954)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_8e54211c2571b933"></a>
## `stb_compress_bc5_block`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | Destination storage for the operation result. † |
| `src_rg_two_byte_per_pixel` | `const: @uchar` | Source block with red and green bytes per pixel for BC5 compression. † |

**LMX result type:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_bc5_block ( unsigned char * dest , const unsigned char * src_rg_two_byte_per_pixel )
```

**Native result:** `STBDDEF void`.

**Call shape [`stb_compress_bc5_block`](../image.lm2#L77974):**

```lm2
image\stb\stb_compress_bc5_block(input_dest input_src_rg_two_byte_per_pixel)
```

**Implementation in header:** [stb_dxt.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-624) · [LMX adapter: image.lm2:77966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77966)

Source: [stb_dxt.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-61) · [LMX adapter: image.lm2:77966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77966) · [stb_dxt.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-61) · [LMX adapter: image.lm2:77966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77966)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a195492b4a42878c"></a>
## `stb_compress_dxt_block`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | Destination storage for the operation result. † |
| `src_rgba_four_bytes_per_pixel` | `const: @uchar` | Source block with four RGBA bytes per pixel for DXT compression. † |
| `alpha` | `int` | Whether alpha data is included in the compressed DXT block. † |
| `mode` | `int` | DXT compression quality and algorithm-selection flags. † |

**LMX result type:** `STBDDEF_void`.

```c
STBDDEF void stb_compress_dxt_block ( unsigned char * dest , const unsigned char * src_rgba_four_bytes_per_pixel , int alpha , int mode )
```

**Native result:** `STBDDEF void`.

**Call shape [`stb_compress_dxt_block`](../image.lm2#L77990):**

```lm2
image\stb\stb_compress_dxt_block(input_dest input_src_rgba_four_bytes_per_pixel input_alpha input_mode)
```

**Implementation in header:** [stb_dxt.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-601) · [LMX adapter: image.lm2:77979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77979)

Source: [stb_dxt.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-59) · [LMX adapter: image.lm2:77979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77979) · [stb_dxt.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=en#line-59) · [LMX adapter: image.lm2:77979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77979)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_6da1feb467611d74"></a>
## `stb_div_eucl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Dividend of the integer division operation. † |
| `value_to_divide_by` | `int` | Divisor of the integer division operation. † |

**LMX result type:** `int`.

```c
extern int stb_div_eucl ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape [`stb_div_eucl`](../image.lm2#L76035):**

```lm2
image\stb\stb_div_eucl(input_value_to_be_divided input_value_to_divide_by)
```

**Implementation in header:** [stb_divide.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-115) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

Source: [stb_divide.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-83) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_39ab95dbb7d5c659"></a>
## `stb_div_floor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Dividend of the integer division operation. † |
| `value_to_divide_by` | `int` | Divisor of the integer division operation. † |

**LMX result type:** `int`.

```c
extern int stb_div_floor ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape [`stb_div_floor`](../image.lm2#L76041):**

```lm2
image\stb\stb_div_floor(input_value_to_be_divided input_value_to_divide_by)
```

**Implementation in header:** [stb_divide.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-106) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

Source: [stb_divide.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-82) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_39e65f8f6d8fb969"></a>
## `stb_div_trunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Dividend of the integer division operation. † |
| `value_to_divide_by` | `int` | Divisor of the integer division operation. † |

**LMX result type:** `int`.

```c
extern int stb_div_trunc ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape [`stb_div_trunc`](../image.lm2#L76047):**

```lm2
image\stb\stb_div_trunc(input_value_to_be_divided input_value_to_divide_by)
```

**Implementation in header:** [stb_divide.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-101) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

Source: [stb_divide.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-81) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_10bb9e9335d8c255"></a>
## `stb_include_file`

Load the file 'filename' and do include-processing on the string therein. note that 'filename' is opened directly; 'path_to_includes' is not used. To free the return value, pass it to stb_include_free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `inject` | `const: @char` | Text inserted when the include processor encounters its injection directive. † |
| `path_to_includes` | `const: @char` | Directory used to resolve included files. † |
| `error` | `@[]char` | Destination buffer for include-processing error information. † |

**LMX result type:** `@char`.

```c
char * stb_include_file ( const char * filename , const char * inject , const char * path_to_includes , char error [ 256 ] )
```

**Native result:** `char *`.

**Call shape [`stb_include_file`](../image.lm2#L76096):**

```lm2
image\stb\stb_include_file(input_filename input_inject input_path_to_includes input_error)
```

**Implementation in header:** [stb_include.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-361) · [LMX adapter: image.lm2:76085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76085)

Source: [stb_include.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-76) · [LMX adapter: image.lm2:76085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76085) · [stb_include.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-78) · [LMX adapter: image.lm2:76085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76085) · [stb_include.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-78) · [LMX adapter: image.lm2:76085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76085)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_2fc037672ca2e91b"></a>
## `stb_include_free`

Free return values of stb_include_xxx

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Previously allocated include-expansion result to release. † |

```c
void stb_include_free ( char * p )
```

**Native result:** `void`.

**Call shape [`stb_include_free`](../image.lm2#L78150):**

```lm2
image\stb\stb_include_free(input_p)
```

**Implementation in header:** [stb_include.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-108) · [LMX adapter: image.lm2:78145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78145)

Source: [stb_include.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-80) · [LMX adapter: image.lm2:78145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78145) · [stb_include.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-81) · [LMX adapter: image.lm2:78145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78145) · [stb_include.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-81) · [LMX adapter: image.lm2:78145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78145)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_c5643ba4d958ca38"></a>
## `stb_include_string`

Do include-processing on the string 'str'. To free the return value, pass it to stb_include_free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `inject` | `const: @char` | Text inserted when the include processor encounters its injection directive. † |
| `path_to_includes` | `const: @char` | Directory used to resolve included files. † |
| `filename_for_line_directive` | `const: @char` | Source filename emitted in generated line directives. † |
| `error` | `@[]char` | Destination buffer for include-processing error information. † |

**LMX result type:** `@char`.

```c
char * stb_include_string ( const char * str , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

**Native result:** `char *`.

**Call shape [`stb_include_string`](../image.lm2#L76112):**

```lm2
image\stb\stb_include_string(input_str input_inject input_path_to_includes input_filename_for_line_directive input_error)
```

<a id="worked-capi_c5643ba4d958ca38"></a>
**LMX example · `stb_include_string`**

Save the address returned by `stb_include_string` and check it before accessing the data.

```lm2
@char: address := image\stb\stb_include_string(str inject path_to_includes filename_for_line_directive givenError)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [stb_include.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-266) · [LMX adapter: image.lm2:76101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76101)

Source: [stb_include.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-70) · [LMX adapter: image.lm2:76101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76101) · [stb_include.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-71) · [LMX adapter: image.lm2:76101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76101) · [stb_include.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-71) · [LMX adapter: image.lm2:76101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76101)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_8d28245e2bee953e"></a>
## `stb_include_strings`

Concatenate the strings 'strs' and do include-processing on the result. To free the return value, pass it to stb_include_free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strs` | `const: @@char` | Array of input text fragments to combine and preprocess. † |
| `count` | `int` | Number of input text fragments. † |
| `inject` | `const: @char` | Text inserted when the include processor encounters its injection directive. † |
| `path_to_includes` | `const: @char` | Directory used to resolve included files. † |
| `filename_for_line_directive` | `const: @char` | Source filename emitted in generated line directives. † |
| `error` | `@[]char` | Destination buffer for include-processing error information. † |

**LMX result type:** `@char`.

```c
char * stb_include_strings ( const char * * strs , int count , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

**Native result:** `char *`.

**Call shape [`stb_include_strings`](../image.lm2#L76321):**

```lm2
image\stb\stb_include_strings(input_strs input_count input_inject input_path_to_includes input_filename_for_line_directive input_error)
```

**Implementation in header:** [stb_include.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-342) · [LMX adapter: image.lm2:76306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76306)

Source: [stb_include.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-73) · [LMX adapter: image.lm2:76306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76306) · [stb_include.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-74) · [LMX adapter: image.lm2:76306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76306) · [stb_include.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=en#line-74) · [LMX adapter: image.lm2:76306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76306)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a84a54298b712ddd"></a>
## `stb_leakcheck_calloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nelem` | `size_t` | Number of elements requested by the tracked calloc operation. † |
| `sz` | `size_t` | Requested allocation size, or element size for the calloc variant. † |
| `file` | `const: @char` | Source filename recorded for allocation diagnostics. † |
| `line` | `int` | Source line recorded for allocation diagnostics. † |

**LMX result type:** `@`.

```c
extern void * stb_leakcheck_calloc ( size_t nelem , size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Call shape [`stb_leakcheck_calloc`](../image.lm2#L78019):**

```lm2
image\stb\stb_leakcheck_calloc(input_nelem input_sz input_file input_line)
```

**Implementation in header:** [stb_leakcheck.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-53) · [LMX adapter: image.lm2:78009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78009)

Source: [stb_leakcheck.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-158) · [LMX adapter: image.lm2:78009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78009) · [stb_leakcheck.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-53) · [LMX adapter: image.lm2:78009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78009)

**Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_3cbc31fd45903c4e"></a>
## `stb_leakcheck_dumpmem`

### Arguments

No arguments.

```c
extern void stb_leakcheck_dumpmem ( void )
```

**Native result:** `void`.

**Call shape [`stb_leakcheck_dumpmem`](../image.lm2#L78073):**

```lm2
image\stb\stb_leakcheck_dumpmem()
```

**Implementation in header:** [stb_leakcheck.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-128) · [LMX adapter: image.lm2:78069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78069)

Source: [stb_leakcheck.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-161) · [LMX adapter: image.lm2:78069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78069)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_c2ebc08b984b8042"></a>
## `stb_leakcheck_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Existing tracked allocation to resize or free. † |

```c
extern void stb_leakcheck_free ( void * ptr )
```

**Native result:** `void`.

**Call shape [`stb_leakcheck_free`](../image.lm2#L78082):**

```lm2
image\stb\stb_leakcheck_free(input_ptr)
```

**Implementation in header:** [stb_leakcheck.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-62) · [LMX adapter: image.lm2:78078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78078)

Source: [stb_leakcheck.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-160) · [LMX adapter: image.lm2:78078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78078) · [stb_leakcheck.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-62) · [LMX adapter: image.lm2:78078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78078)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_07a8956af23d230e"></a>
## `stb_leakcheck_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sz` | `size_t` | Requested allocation size, or element size for the calloc variant. † |
| `file` | `const: @char` | Source filename recorded for allocation diagnostics. † |
| `line` | `int` | Source line recorded for allocation diagnostics. † |

**LMX result type:** `@`.

```c
extern void * stb_leakcheck_malloc ( size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Call shape [`stb_leakcheck_malloc`](../image.lm2#L78004):**

```lm2
image\stb\stb_leakcheck_malloc(input_sz input_file input_line)
```

**Implementation in header:** [stb_leakcheck.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-38) · [LMX adapter: image.lm2:77995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77995)

Source: [stb_leakcheck.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-157) · [LMX adapter: image.lm2:77995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77995) · [stb_leakcheck.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-38) · [LMX adapter: image.lm2:77995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77995)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_fe7effb7d0d8e951"></a>
## `stb_leakcheck_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Existing tracked allocation to resize or free. † |
| `sz` | `size_t` | Requested allocation size, or element size for the calloc variant. † |
| `file` | `const: @char` | Source filename recorded for allocation diagnostics. † |
| `line` | `int` | Source line recorded for allocation diagnostics. † |

**LMX result type:** `@`.

```c
extern void * stb_leakcheck_realloc ( void * ptr , size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Call shape [`stb_leakcheck_realloc`](../image.lm2#L76867):**

```lm2
image\stb\stb_leakcheck_realloc(input_ptr input_sz input_file input_line)
```

**Implementation in header:** [stb_leakcheck.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-80) · [LMX adapter: image.lm2:76856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76856)

Source: [stb_leakcheck.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-159) · [LMX adapter: image.lm2:76856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76856) · [stb_leakcheck.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=en#line-80) · [LMX adapter: image.lm2:76856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76856)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_fb06337e95c622d7"></a>
## `stb_mod_eucl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Dividend of the integer division operation. † |
| `value_to_divide_by` | `int` | Divisor of the integer division operation. † |

**LMX result type:** `int`.

```c
extern int stb_mod_eucl ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape [`stb_mod_eucl`](../image.lm2#L76053):**

```lm2
image\stb\stb_mod_eucl(input_value_to_be_divided input_value_to_divide_by)
```

<a id="worked-capi_fb06337e95c622d7"></a>
**LMX example · `stb_mod_eucl`**

Compare the result of `stb_mod_eucl` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\stb\stb_mod_eucl(value_to_be_divided value_to_divide_by)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [stb_divide.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-138) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

Source: [stb_divide.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-86) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_cf6cf2931639ebc3"></a>
## `stb_mod_floor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Dividend of the integer division operation. † |
| `value_to_divide_by` | `int` | Divisor of the integer division operation. † |

**LMX result type:** `int`.

```c
extern int stb_mod_floor ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape [`stb_mod_floor`](../image.lm2#L76059):**

```lm2
image\stb\stb_mod_floor(input_value_to_be_divided input_value_to_divide_by)
```

**Implementation in header:** [stb_divide.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-129) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

Source: [stb_divide.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-85) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_5b1fcd9f44886e77"></a>
## `stb_mod_trunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Dividend of the integer division operation. † |
| `value_to_divide_by` | `int` | Divisor of the integer division operation. † |

**LMX result type:** `int`.

```c
extern int stb_mod_trunc ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape [`stb_mod_trunc`](../image.lm2#L76065):**

```lm2
image\stb\stb_mod_trunc(input_value_to_be_divided input_value_to_divide_by)
```

**Implementation in header:** [stb_divide.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-124) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

Source: [stb_divide.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=en#line-84) · [LMX adapter: image.lm2:76029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_f1c35c9c4e3f33b4"></a>
## `stb_perlin_fbm_noise3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Noise-sampling coordinate on the x axis. † |
| `y` | `float` | Noise-sampling coordinate on the y axis. † |
| `z` | `float` | Noise-sampling coordinate on the z axis. † |
| `lacunarity` | `float` | Frequency multiplier between successive noise octaves. † |
| `gain` | `float` | Amplitude multiplier between successive noise octaves. † |
| `octaves` | `int` | Number of noise octaves to combine. † |

**LMX result type:** `float`.

```c
extern float stb_perlin_fbm_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )
```

**Native result:** `float`.

**Call shape [`stb_perlin_fbm_noise3`](../math.lm2#L39900):**

```lm2
math\stb\stb_perlin_fbm_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
```

**Implementation in header:** [stb_perlin.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-445) · [LMX adapter: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39889)

Source: [stb_perlin.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-121) · [LMX adapter: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39889) · [stb_perlin.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-121) · [LMX adapter: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39889)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_43db81fc6c524cbf"></a>
## `stb_perlin_noise3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Noise-sampling coordinate on the x axis. † |
| `y` | `float` | Noise-sampling coordinate on the y axis. † |
| `z` | `float` | Noise-sampling coordinate on the z axis. † |
| `x_wrap` | `int` | Repeat period of the noise on the x axis. † |
| `y_wrap` | `int` | Repeat period of the noise on the y axis. † |
| `z_wrap` | `int` | Repeat period of the noise on the z axis. † |

**LMX result type:** `float`.

```c
extern float stb_perlin_noise3 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap )
```

**Native result:** `float`.

**Call shape [`stb_perlin_noise3`](../math.lm2#L39926):**

```lm2
math\stb\stb_perlin_noise3(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap)
```

**Implementation in header:** [stb_perlin.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-410) · [LMX adapter: math.lm2:39915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39915)

Source: [stb_perlin.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-111) · [LMX adapter: math.lm2:39915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39915) · [stb_perlin.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-111) · [LMX adapter: math.lm2:39915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39915)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_31e77bc04acc5963"></a>
## `stb_perlin_noise3_derivatives`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Noise-sampling coordinate on the x axis. † |
| `y` | `float` | Noise-sampling coordinate on the y axis. † |
| `z` | `float` | Noise-sampling coordinate on the z axis. † |
| `x_wrap` | `int` | Repeat period of the noise on the x axis. † |
| `y_wrap` | `int` | Repeat period of the noise on the y axis. † |
| `z_wrap` | `int` | Repeat period of the noise on the z axis. † |
| `seed` | `int` | Seed selecting the deterministic noise variation. † |
| `dx` | `@float` | Result location for the noise derivative along the x axis. † |
| `dy` | `@float` | Result location for the noise derivative along the y axis. † |
| `dz` | `@float` | Result location for the noise derivative along the z axis. † |

**LMX result type:** `float`.

```c
extern float stb_perlin_noise3_derivatives ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed , float * dx , float * dy , float * dz )
```

**Native result:** `float`.

**Call shape [`stb_perlin_noise3_derivatives`](../math.lm2#L39964):**

```lm2
math\stb\stb_perlin_noise3_derivatives(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed input_dx input_dy input_dz)
```

**Implementation in header:** [stb_perlin.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-367) · [LMX adapter: math.lm2:39948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39948)

Source: [stb_perlin.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-119) · [LMX adapter: math.lm2:39948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39948) · [stb_perlin.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-119) · [LMX adapter: math.lm2:39948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39948)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1ce1760ce1111811"></a>
## `stb_perlin_noise3_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Noise-sampling coordinate on the x axis. † |
| `y` | `float` | Noise-sampling coordinate on the y axis. † |
| `z` | `float` | Noise-sampling coordinate on the z axis. † |
| `x_wrap` | `int` | Repeat period of the noise on the x axis. † |
| `y_wrap` | `int` | Repeat period of the noise on the y axis. † |
| `z_wrap` | `int` | Repeat period of the noise on the z axis. † |
| `seed` | `int` | Seed selecting the deterministic noise variation. † |

**LMX result type:** `float`.

```c
extern float stb_perlin_noise3_seed ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed )
```

**Native result:** `float`.

**Call shape [`stb_perlin_noise3_seed`](../math.lm2#L39943):**

```lm2
math\stb\stb_perlin_noise3_seed(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
```

**Implementation in header:** [stb_perlin.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-415) · [LMX adapter: math.lm2:39931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39931)

Source: [stb_perlin.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-117) · [LMX adapter: math.lm2:39931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39931) · [stb_perlin.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-117) · [LMX adapter: math.lm2:39931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39931)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_83d6ee6775c718ed"></a>
## `stb_perlin_noise3_wrap_nonpow2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Noise-sampling coordinate on the x axis. † |
| `y` | `float` | Noise-sampling coordinate on the y axis. † |
| `z` | `float` | Noise-sampling coordinate on the z axis. † |
| `x_wrap` | `int` | Repeat period of the noise on the x axis. † |
| `y_wrap` | `int` | Repeat period of the noise on the y axis. † |
| `z_wrap` | `int` | Repeat period of the noise on the z axis. † |
| `seed` | `uchar` | Seed selecting the deterministic noise variation. † |

**LMX result type:** `float`.

```c
extern float stb_perlin_noise3_wrap_nonpow2 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , unsigned char seed )
```

**Native result:** `float`.

**Call shape [`stb_perlin_noise3_wrap_nonpow2`](../math.lm2#L39982):**

```lm2
math\stb\stb_perlin_noise3_wrap_nonpow2(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
```

**Implementation in header:** [stb_perlin.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-420) · [LMX adapter: math.lm2:39969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39969)

Source: [stb_perlin.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-118) · [LMX adapter: math.lm2:39969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39969) · [stb_perlin.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-118) · [LMX adapter: math.lm2:39969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39969)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_6193233e15f55521"></a>
## `stb_perlin_ridge_noise3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Noise-sampling coordinate on the x axis. † |
| `y` | `float` | Noise-sampling coordinate on the y axis. † |
| `z` | `float` | Noise-sampling coordinate on the z axis. † |
| `lacunarity` | `float` | Frequency multiplier between successive noise octaves. † |
| `gain` | `float` | Amplitude multiplier between successive noise octaves. † |
| `offset` | `float` | Offset used when forming the ridged-noise contribution. † |
| `octaves` | `int` | Number of noise octaves to combine. † |

**LMX result type:** `float`.

```c
extern float stb_perlin_ridge_noise3 ( float x , float y , float z , float lacunarity , float gain , float offset , int octaves )
```

**Native result:** `float`.

**Call shape [`stb_perlin_ridge_noise3`](../math.lm2#L39884):**

```lm2
math\stb\stb_perlin_ridge_noise3(input_x input_y input_z input_lacunarity input_gain input_offset input_octaves)
```

**Implementation in header:** [stb_perlin.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-425) · [LMX adapter: math.lm2:39872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39872)

Source: [stb_perlin.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-120) · [LMX adapter: math.lm2:39872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39872) · [stb_perlin.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-120) · [LMX adapter: math.lm2:39872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39872)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_8740dbae905613df"></a>
## `stb_perlin_turbulence_noise3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | Noise-sampling coordinate on the x axis. † |
| `y` | `float` | Noise-sampling coordinate on the y axis. † |
| `z` | `float` | Noise-sampling coordinate on the z axis. † |
| `lacunarity` | `float` | Frequency multiplier between successive noise octaves. † |
| `gain` | `float` | Amplitude multiplier between successive noise octaves. † |
| `octaves` | `int` | Number of noise octaves to combine. † |

**LMX result type:** `float`.

```c
extern float stb_perlin_turbulence_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )
```

**Native result:** `float`.

**Call shape [`stb_perlin_turbulence_noise3`](../math.lm2#L39910):**

```lm2
math\stb\stb_perlin_turbulence_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
```

<a id="worked-capi_8740dbae905613df"></a>
**LMX example · `stb_perlin_turbulence_noise3`**

Measure how far the result of `stb_perlin_turbulence_noise3` lies from `reference`.

```lm2
float:
    observed := math\stb\stb_perlin_turbulence_noise3(x y z lacunarity gain octaves)
    difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [stb_perlin.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-460) · [LMX adapter: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39889)

Source: [stb_perlin.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-122) · [LMX adapter: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39889) · [stb_perlin.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=en#line-122) · [LMX adapter: math.lm2:39889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39889)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Perlin noise](https://en.wikipedia.org/wiki/Perlin_noise) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_9c40e5826bd2e1d6"></a>
## `stbcc_get_unique_id`

get a unique id for the connected component this is in; it's not necessarily small, you'll need a hash table or something to remap it (or just use

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@stbcc_grid` | Connectivity grid whose open cells and connected regions are maintained. † |
| `x` | `int` | Grid-cell coordinate on the x axis. † |
| `y` | `int` | Grid-cell coordinate on the y axis. † |

**LMX result type:** `uint`.

```c
extern unsigned int stbcc_get_unique_id ( stbcc_grid * g , int x , int y )
```

**Native result:** `unsigned int`.

**Call shape [`stbcc_get_unique_id`](../image.lm2#L76991):**

```lm2
image\stb\stbcc_get_unique_id(input_g input_x input_y)
```

**Implementation in header:** [stb_connected_components.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-297) · [LMX adapter: image.lm2:76981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76981)

Source: [stb_connected_components.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-133) · [LMX adapter: image.lm2:76981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76981) · [stb_connected_components.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-135) · [LMX adapter: image.lm2:76981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76981) · [stb_connected_components.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-135) · [LMX adapter: image.lm2:76981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_f4f68748e9e2c5b4"></a>
## `stbcc_grid_sizeof`

///////////////////////////////////////////////////////////////////////////////////////

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
extern size_t stbcc_grid_sizeof ( void )
```

**Native result:** `size_t`.

**Call shape [`stbcc_grid_sizeof`](../image.lm2#L78066):**

```lm2
image\stb\stbcc_grid_sizeof()
```

<a id="worked-capi_f4f68748e9e2c5b4"></a>
**LMX example · `stbcc_grid_sizeof`**

Compare the result of `stbcc_grid_sizeof` with a threshold of 16, including the boundary.

```lm2
size_t: measured := image\stb\stbcc_grid_sizeof()
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

initialization

you allocate the grid data structure to this size (note that it will be very big!!!)

</details>

**Implementation in header:** [stb_connected_components.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-583) · [LMX adapter: image.lm2:78060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78060)

Source: [stb_connected_components.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-95) · [LMX adapter: image.lm2:78060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78060) · [stb_connected_components.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-101) · [LMX adapter: image.lm2:78060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78060)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_467a2d02c0bdd49f"></a>
## `stbcc_init_grid`

initialize the grid, value of map[] is 0 = traversable, non-0 is solid

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@stbcc_grid` | Connectivity grid whose open cells and connected regions are maintained. † |
| `map` | `@uchar` | Input occupancy map used to initialize grid connectivity. † |
| `w` | `int` | Grid width in cells. † |
| `h` | `int` | Grid height in cells. † |

```c
extern void stbcc_init_grid ( stbcc_grid * g , unsigned char * map , int w , int h )
```

**Native result:** `void`.

**Call shape [`stbcc_init_grid`](../image.lm2#L77036):**

```lm2
image\stb\stbcc_init_grid(input_g input_map input_w input_h)
```

**Implementation in header:** [stb_connected_components.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-588) · [LMX adapter: image.lm2:77026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77026)

Source: [stb_connected_components.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-103) · [LMX adapter: image.lm2:77026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77026) · [stb_connected_components.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-104) · [LMX adapter: image.lm2:77026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77026) · [stb_connected_components.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-104) · [LMX adapter: image.lm2:77026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77026)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_10bfab31d13a94a6"></a>
## `stbcc_query_grid_node_connection`

query if two grid squares are reachable from each other

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@stbcc_grid` | Connectivity grid whose open cells and connected regions are maintained. † |
| `x1` | `int` | Grid-cell coordinate on the x axis. † |
| `y1` | `int` | Grid-cell coordinate on the y axis. † |
| `x2` | `int` | Grid-cell coordinate on the x axis. † |
| `y2` | `int` | Grid-cell coordinate on the y axis. † |

**LMX result type:** `int`.

```c
extern int stbcc_query_grid_node_connection ( stbcc_grid * g , int x1 , int y1 , int x2 , int y2 )
```

**Native result:** `int`.

**Call shape [`stbcc_query_grid_node_connection`](../image.lm2#L77021):**

```lm2
image\stb\stbcc_query_grid_node_connection(input_g input_x1 input_y1 input_x2 input_y2)
```

**Implementation in header:** [stb_connected_components.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-273) · [LMX adapter: image.lm2:77010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77010)

Source: [stb_connected_components.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-116) · [LMX adapter: image.lm2:77010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77010) · [stb_connected_components.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-117) · [LMX adapter: image.lm2:77010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77010) · [stb_connected_components.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-117) · [LMX adapter: image.lm2:77010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77010)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_f782f266dbbe23e2"></a>
## `stbcc_query_grid_open`

query the grid data structure for whether a given square is open or not

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@stbcc_grid` | Connectivity grid whose open cells and connected regions are maintained. † |
| `x` | `int` | Grid-cell coordinate on the x axis. † |
| `y` | `int` | Grid-cell coordinate on the y axis. † |

**LMX result type:** `int`.

```c
extern int stbcc_query_grid_open ( stbcc_grid * g , int x , int y )
```

**Native result:** `int`.

**Call shape [`stbcc_query_grid_open`](../image.lm2#L76977):**

```lm2
image\stb\stbcc_query_grid_open(input_g input_x input_y)
```

**Implementation in header:** [stb_connected_components.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-292) · [LMX adapter: image.lm2:76968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76968)

Source: [stb_connected_components.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-130) · [LMX adapter: image.lm2:76968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76968) · [stb_connected_components.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-131) · [LMX adapter: image.lm2:76968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76968) · [stb_connected_components.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-131) · [LMX adapter: image.lm2:76968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76968)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_487151b028e10e0b"></a>
## `stbcc_update_batch_begin`

///////////////////////////////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@stbcc_grid` | Connectivity grid whose open cells and connected regions are maintained. † |

```c
extern void stbcc_update_batch_begin ( stbcc_grid * g )
```

**Native result:** `void`.

**Call shape [`stbcc_update_batch_begin`](../image.lm2#L78187):**

```lm2
image\stb\stbcc_update_batch_begin(input_g)
```

<details>
<summary>Details from the library documentation</summary>

bonus functions

wrap multiple stbcc_update_grid calls in these function to compute
multiple updates more efficiently; cannot make queries inside batch

</details>

**Implementation in header:** [stb_connected_components.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-570) · [LMX adapter: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78182)

Source: [stb_connected_components.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-120) · [LMX adapter: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78182) · [stb_connected_components.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-127) · [LMX adapter: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78182) · [stb_connected_components.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-127) · [LMX adapter: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_bec6d8d551a229a3"></a>
## `stbcc_update_batch_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@stbcc_grid` | Connectivity grid whose open cells and connected regions are maintained. † |

```c
extern void stbcc_update_batch_end ( stbcc_grid * g )
```

**Native result:** `void`.

**Call shape [`stbcc_update_batch_end`](../image.lm2#L78192):**

```lm2
image\stb\stbcc_update_batch_end(input_g)
```

**Implementation in header:** [stb_connected_components.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-576) · [LMX adapter: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78182)

Source: [stb_connected_components.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-128) · [LMX adapter: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78182) · [stb_connected_components.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-128) · [LMX adapter: image.lm2:78182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_becf28a738447ad2"></a>
## `stbcc_update_grid`

///////////////////////////////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@stbcc_grid` | Connectivity grid whose open cells and connected regions are maintained. † |
| `x` | `int` | Grid-cell coordinate on the x axis. † |
| `y` | `int` | Grid-cell coordinate on the y axis. † |
| `solid` | `int` | Whether the updated grid cell is solid rather than open. † |

```c
extern void stbcc_update_grid ( stbcc_grid * g , int x , int y , int solid )
```

**Native result:** `void`.

**Call shape [`stbcc_update_grid`](../image.lm2#L77005):**

```lm2
image\stb\stbcc_update_grid(input_g input_x input_y input_solid)
```

<details>
<summary>Details from the library documentation</summary>

main functionality

update a grid square state, 0 = traversable, non-0 is solid
i can add a batch-update if it's needed

</details>

**Implementation in header:** [stb_connected_components.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-529) · [LMX adapter: image.lm2:76996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76996)

Source: [stb_connected_components.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-107) · [LMX adapter: image.lm2:76996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76996) · [stb_connected_components.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-114) · [LMX adapter: image.lm2:76996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76996) · [stb_connected_components.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=en#line-114) · [LMX adapter: image.lm2:76996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76996)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_5af6aae7126dd558"></a>
## `stbds_arrfreef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Dynamic array or hash-table storage used by this operation. † |

```c
extern void stbds_arrfreef ( void * a )
```

**Native result:** `void`.

**Call shape [`stbds_arrfreef`](../seq.lm2#L5760):**

```lm2
seq\stb\stbds_arrfreef(input_a)
```

**Implementation in header:** [stb_ds.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-855) · [LMX adapter: seq.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5756)

Source: [stb_ds.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-535) · [LMX adapter: seq.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5756) · [stb_ds.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-535) · [LMX adapter: seq.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5756)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1c35c966fdd19f62"></a>
## `stbds_arrgrowf`

stbds_arr implementation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Dynamic array or hash-table storage used by this operation. † |
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |
| `addlen` | `size_t` | Number of additional array elements requested. † |
| `min_cap` | `size_t` | Minimum required dynamic-array capacity. † |

**LMX result type:** `@`.

```c
extern void * stbds_arrgrowf ( void * a , size_t elemsize , size_t addlen , size_t min_cap )
```

**Native result:** `void *`.

**Call shape [`stbds_arrgrowf`](../seq.lm2#L5706):**

```lm2
seq\stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
```

<details>
<summary>Details from the library documentation</summary>

int *prev_allocs[65536];
int num_prev;

</details>

**Implementation in header:** [stb_ds.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-819) · [LMX adapter: seq.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5696)

Source: [stb_ds.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-812) · [LMX adapter: seq.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5696) · [stb_ds.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-534) · [LMX adapter: seq.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5696) · [stb_ds.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-534) · [LMX adapter: seq.lm2:5696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5696)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_6211526ca91c9657"></a>
## `stbds_hash_bytes`

these are the hash functions used internally if you want to test them or use them for other purposes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Input bytes whose hash is calculated. † |
| `len` | `size_t` | Number of input bytes included in the hash. † |
| `seed` | `size_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `size_t`.

```c
extern size_t stbds_hash_bytes ( void * p , size_t len , size_t seed )
```

**Native result:** `size_t`.

**Call shape [`stbds_hash_bytes`](../seq.lm2#L5691):**

```lm2
seq\stb\stbds_hash_bytes(input_p input_len input_seed)
```

**Implementation in header:** [stb_ds.h:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1173) · [LMX adapter: seq.lm2:5682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5682)

Source: [stb_ds.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-517) · [LMX adapter: seq.lm2:5682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5682) · [stb_ds.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-518) · [LMX adapter: seq.lm2:5682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5682) · [stb_ds.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-518) · [LMX adapter: seq.lm2:5682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5682)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_bcca1658f75dc7f9"></a>
## `stbds_hash_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `seed` | `size_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `size_t`.

```c
extern size_t stbds_hash_string ( char * str , size_t seed )
```

**Native result:** `size_t`.

**Call shape [`stbds_hash_string`](../seq.lm2#L5718):**

```lm2
seq\stb\stbds_hash_string(input_str input_seed)
```

**Implementation in header:** [stb_ds.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1072) · [LMX adapter: seq.lm2:5711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5711)

Source: [stb_ds.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-519) · [LMX adapter: seq.lm2:5711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5711)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_54e384ec538dab20"></a>
## `stbds_hmdel_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Dynamic array or hash-table storage used by this operation. † |
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |
| `key` | `const: @` | Key value used to look up, insert or remove the hash-table entry. † |
| `keysize` | `size_t` | Length or extent of the data referenced by `key`. † |
| `keyoffset` | `size_t` | Byte offset of the key within a table entry. † |
| `mode` | `int` | Key or string-storage mode used by the hash-table operation. † |

**LMX result type:** `@`.

```c
extern void * stbds_hmdel_key ( void * a , size_t elemsize , const void * key , size_t keysize , size_t keyoffset , int mode )
```

**Native result:** `void *`.

**Call shape [`stbds_hmdel_key`](../seq.lm2#L5677):**

```lm2
seq\stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
```

**Implementation in header:** [stb_ds.h:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1512) · [LMX adapter: seq.lm2:5663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5663)

Source: [stb_ds.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-541) · [LMX adapter: seq.lm2:5663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5663) · [stb_ds.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-541) · [LMX adapter: seq.lm2:5663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5663)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_e05defe3141c41e9"></a>
## `stbds_hmfree_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Hash-table allocation to release. † |
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |

```c
extern void stbds_hmfree_func ( void * p , size_t elemsize )
```

**Native result:** `void`.

**Call shape [`stbds_hmfree_func`](../seq.lm2#L5611):**

```lm2
seq\stb\stbds_hmfree_func(input_p input_elemsize)
```

**Implementation in header:** [stb_ds.h:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1273) · [LMX adapter: seq.lm2:5605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5605)

Source: [stb_ds.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-536) · [LMX adapter: seq.lm2:5605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5605) · [stb_ds.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-536) · [LMX adapter: seq.lm2:5605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5605)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_f794267d886a135f"></a>
## `stbds_hmget_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Dynamic array or hash-table storage used by this operation. † |
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |
| `key` | `const: @` | Key value used to look up, insert or remove the hash-table entry. † |
| `keysize` | `size_t` | Length or extent of the data referenced by `key`. † |
| `mode` | `int` | Key or string-storage mode used by the hash-table operation. † |

**LMX result type:** `@`.

```c
extern void * stbds_hmget_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Native result:** `void *`.

**Call shape [`stbds_hmget_key`](../seq.lm2#L5629):**

```lm2
seq\stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
```

**Implementation in header:** [stb_ds.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1362) · [LMX adapter: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5616)

Source: [stb_ds.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-537) · [LMX adapter: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5616) · [stb_ds.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-537) · [LMX adapter: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5616)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_5ddb6bd12218d75c"></a>
## `stbds_hmget_key_ts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Dynamic array or hash-table storage used by this operation. † |
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |
| `key` | `const: @` | Key value used to look up, insert or remove the hash-table entry. † |
| `keysize` | `size_t` | Length or extent of the data referenced by `key`. † |
| `temp` | `@ptrdiff_t` | Temporary result location used by the thread-safe hash lookup. † |
| `mode` | `int` | Key or string-storage mode used by the hash-table operation. † |

**LMX result type:** `@`.

```c
extern void * stbds_hmget_key_ts ( void * a , size_t elemsize , const void * key , size_t keysize , ptrdiff_t * temp , int mode )
```

**Native result:** `void *`.

**Call shape [`stbds_hmget_key_ts`](../seq.lm2#L5658):**

```lm2
seq\stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
```

**Implementation in header:** [stb_ds.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1327) · [LMX adapter: seq.lm2:5643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5643)

Source: [stb_ds.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-538) · [LMX adapter: seq.lm2:5643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5643) · [stb_ds.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-538) · [LMX adapter: seq.lm2:5643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5643)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_9d091ee7573457a6"></a>
## `stbds_hminit_impl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Dynamic array or hash-table storage used by this operation. † |
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |

**LMX result type:** `@`.

```c
extern void * stbds_hminit_impl ( void * a , size_t elemsize )
```

**Native result:** `void *`.

**Call shape [`stbds_hminit_impl`](../seq.lm2#L5595):**

```lm2
seq\stb\stbds_hminit_impl(input_a input_elemsize)
```

**Implementation in header:** [stb_ds.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1349) · [LMX adapter: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5588)

Source: [stb_ds.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-543) · [LMX adapter: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5588) · [stb_ds.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-543) · [LMX adapter: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5588)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1f2a5c9bca062d35"></a>
## `stbds_hmput_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Dynamic array or hash-table storage used by this operation. † |
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |

**LMX result type:** `@`.

```c
extern void * stbds_hmput_default ( void * a , size_t elemsize )
```

**Native result:** `void *`.

**Call shape [`stbds_hmput_default`](../seq.lm2#L5601):**

```lm2
seq\stb\stbds_hmput_default(input_a input_elemsize)
```

**Implementation in header:** [stb_ds.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1376) · [LMX adapter: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5588)

Source: [stb_ds.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-539) · [LMX adapter: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5588) · [stb_ds.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-539) · [LMX adapter: seq.lm2:5588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5588)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_657ae7af41d95dd2"></a>
## `stbds_hmput_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@` | Dynamic array or hash-table storage used by this operation. † |
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |
| `key` | `const: @` | Key value used to look up, insert or remove the hash-table entry. † |
| `keysize` | `size_t` | Length or extent of the data referenced by `key`. † |
| `mode` | `int` | Key or string-storage mode used by the hash-table operation. † |

**LMX result type:** `@`.

```c
extern void * stbds_hmput_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Native result:** `void *`.

**Call shape [`stbds_hmput_key`](../seq.lm2#L5638):**

```lm2
seq\stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
```

**Implementation in header:** [stb_ds.h:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1393) · [LMX adapter: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5616)

Source: [stb_ds.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-540) · [LMX adapter: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5616) · [stb_ds.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-540) · [LMX adapter: seq.lm2:5616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5616)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_5bd3b03bb8fc2135"></a>
## `stbds_rand_seed`

for security against attackers, seed the library with a random number, at least time() but stronger is better

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `size_t` | Seed mixed into the hash calculation. † |

```c
extern void stbds_rand_seed ( size_t seed )
```

**Native result:** `void`.

**Call shape [`stbds_rand_seed`](../seq.lm2#L5779):**

```lm2
seq\stb\stbds_rand_seed(input_seed)
```

**Implementation in header:** [stb_ds.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-907) · [LMX adapter: seq.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5774)

Source: [stb_ds.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-514) · [LMX adapter: seq.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5774) · [stb_ds.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-515) · [LMX adapter: seq.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5774)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1c0923d7e39681fe"></a>
## `stbds_shmode_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `elemsize` | `size_t` | Size of each array or hash-table entry in bytes. † |
| `mode` | `int` | Key or string-storage mode used by the hash-table operation. † |

**LMX result type:** `@`.

```c
extern void * stbds_shmode_func ( size_t elemsize , int mode )
```

**Native result:** `void *`.

**Call shape [`stbds_shmode_func`](../seq.lm2#L5742):**

```lm2
seq\stb\stbds_shmode_func(input_elemsize input_mode)
```

**Implementation in header:** [stb_ds.h:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1501) · [LMX adapter: seq.lm2:5735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5735)

Source: [stb_ds.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-542) · [LMX adapter: seq.lm2:5735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5735) · [stb_ds.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-542) · [LMX adapter: seq.lm2:5735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5735)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_c0df1e39f82fde06"></a>
## `stbds_stralloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@stbds_string_arena` | String-arena state used to allocate or reset stored strings. † |
| `str` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
extern char * stbds_stralloc ( stbds_string_arena * a , char * str )
```

**Native result:** `char *`.

**Call shape [`stbds_stralloc`](../seq.lm2#L5730):**

```lm2
seq\stb\stbds_stralloc(input_a input_str)
```

**Implementation in header:** [stb_ds.h:1591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1591) · [LMX adapter: seq.lm2:5723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5723)

Source: [stb_ds.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-523) · [LMX adapter: seq.lm2:5723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5723) · [stb_ds.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-523) · [LMX adapter: seq.lm2:5723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5723)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_893096e1f030d522"></a>
## `stbds_strreset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@stbds_string_arena` | String-arena state used to allocate or reset stored strings. † |

```c
extern void stbds_strreset ( stbds_string_arena * a )
```

**Native result:** `void`.

**Call shape [`stbds_strreset`](../seq.lm2#L5769):**

```lm2
seq\stb\stbds_strreset(input_a)
```

**Implementation in header:** [stb_ds.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1639) · [LMX adapter: seq.lm2:5765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5765)

Source: [stb_ds.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-524) · [LMX adapter: seq.lm2:5765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5765) · [stb_ds.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-524) · [LMX adapter: seq.lm2:5765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_361fda3e73429a48"></a>
## `stbds_unit_tests`

have to #define STBDS_UNIT_TESTS to call this

### Arguments

No arguments.

```c
extern void stbds_unit_tests ( void )
```

**Native result:** `void`.

**Call shape [`stbds_unit_tests`](../seq.lm2#L5751):**

```lm2
seq\stb\stbds_unit_tests()
```

**Implementation in header:** [stb_ds.h:1682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1682) · [LMX adapter: seq.lm2:5746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5746)

Source: [stb_ds.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-526) · [LMX adapter: seq.lm2:5746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5746) · [stb_ds.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-527) · [LMX adapter: seq.lm2:5746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5746)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1a428404bb9918e3"></a>
## `stbhw_build_tileset_from_image`

build a tileset from an image that conforms to a template created by this library. (you allocate storage for stbhw_tileset and function fills it out; memory for individual tiles are malloc()ed). returns non-zero on success, 0 on error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ts` | `@stbhw_tileset` | Destination tileset populated from the template image. † |
| `pixels` | `@uchar` | Pixel data used as the template source or generated image destination. † |
| `stride_in_bytes` | `int` | Byte distance between consecutive image rows. † |
| `w` | `int` | Image width in pixels. † |
| `h` | `int` | Image height in pixels. † |

**LMX result type:** `int`.

```c
STBHW_EXTERN int stbhw_build_tileset_from_image ( stbhw_tileset * ts , unsigned char * pixels , int stride_in_bytes , int w , int h )
```

**Native result:** `int`.

**Call shape [`stbhw_build_tileset_from_image`](../image.lm2#L77106):**

```lm2
image\stb\stbhw_build_tileset_from_image(input_ts input_pixels input_stride_in_bytes input_w input_h)
```

**Implementation in header:** [stb_herringbone_wang_tile.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-882) · [LMX adapter: image.lm2:77092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77092)

Source: [stb_herringbone_wang_tile.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-179) · [LMX adapter: image.lm2:77092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77092) · [stb_herringbone_wang_tile.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-183) · [LMX adapter: image.lm2:77092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77092) · [stb_herringbone_wang_tile.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-183) · [LMX adapter: image.lm2:77092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77092)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_88cde5c564e536f0"></a>
## `stbhw_free_tileset`

free a tileset built by stbhw_build_tileset_from_image

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ts` | `@stbhw_tileset` | Wang tileset whose internal allocations are released. † |

```c
STBHW_EXTERN void stbhw_free_tileset ( stbhw_tileset * ts )
```

**Native result:** `void`.

**Call shape [`stbhw_free_tileset`](../image.lm2#L78202):**

```lm2
image\stb\stbhw_free_tileset(input_ts)
```

**Implementation in header:** [stb_herringbone_wang_tile.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-950) · [LMX adapter: image.lm2:78197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78197)

Source: [stb_herringbone_wang_tile.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-186) · [LMX adapter: image.lm2:78197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78197) · [stb_herringbone_wang_tile.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-187) · [LMX adapter: image.lm2:78197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78197) · [stb_herringbone_wang_tile.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-187) · [LMX adapter: image.lm2:78197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78197)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_8db19f06df79f425"></a>
## `stbhw_generate_image`

generate a map that is w * h pixels (3-bytes each) returns non-zero on success, 0 on error not thread-safe (uses a global data structure to avoid memory management) weighting should be NULL, as non-NULL weighting is currently untested

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ts` | `@stbhw_tileset` | Prepared Wang tileset used to generate the image. † |
| `weighting` | `@@int` | Tile-selection weights used by the procedural image generator. † |
| `pixels` | `@uchar` | Pixel data used as the template source or generated image destination. † |
| `stride_in_bytes` | `int` | Byte distance between consecutive image rows. † |
| `w` | `int` | Image width in pixels. † |
| `h` | `int` | Image height in pixels. † |

**LMX result type:** `int`.

```c
STBHW_EXTERN int stbhw_generate_image ( stbhw_tileset * ts , int * * weighting , unsigned char * pixels , int stride_in_bytes , int w , int h )
```

**Native result:** `int`.

**Call shape [`stbhw_generate_image`](../image.lm2#L77087):**

```lm2
image\stb\stbhw_generate_image(input_ts input_weighting input_pixels input_stride_in_bytes input_w input_h)
```

**Implementation in header:** [stb_herringbone_wang_tile.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-702) · [LMX adapter: image.lm2:77071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77071)

Source: [stb_herringbone_wang_tile.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-189) · [LMX adapter: image.lm2:77071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77071) · [stb_herringbone_wang_tile.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-193) · [LMX adapter: image.lm2:77071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77071) · [stb_herringbone_wang_tile.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-193) · [LMX adapter: image.lm2:77071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77071)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_cacd7946fdd106cd"></a>
## `stbhw_get_last_error`

returns description of last error produced by any function (not thread-safe)

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
STBHW_EXTERN const char * stbhw_get_last_error ( void )
```

**Native result:** `const char *`.

**Call shape [`stbhw_get_last_error`](../image.lm2#L78029):**

```lm2
image\stb\stbhw_get_last_error()
```

**Implementation in header:** [stb_herringbone_wang_tile.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-357) · [LMX adapter: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78023)

Source: [stb_herringbone_wang_tile.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-176) · [LMX adapter: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78023) · [stb_herringbone_wang_tile.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-177) · [LMX adapter: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78023)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_0853a51ca9ccf512"></a>
## `stbhw_get_template_size`

computes the size needed for the template image

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@stbhw_config` | Herringbone Wang-tile template configuration. † |
| `w` | `@int` | Result location for the required template-image width. † |
| `h` | `@int` | Result location for the required template-image height. † |

```c
STBHW_EXTERN void stbhw_get_template_size ( stbhw_config * c , int * w , int * h )
```

**Native result:** `void`.

**Call shape [`stbhw_get_template_size`](../image.lm2#L77049):**

```lm2
image\stb\stbhw_get_template_size(input_c input_w input_h)
```

<a id="worked-capi_0853a51ca9ccf512"></a>
**LMX example · `stbhw_get_template_size`**

Count calls to `stbhw_get_template_size` while processing the next item.

```lm2
if: hasItem
    image\stb\stbhw_get_template_size(c w h)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [stb_herringbone_wang_tile.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-487) · [LMX adapter: image.lm2:77041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77041)

Source: [stb_herringbone_wang_tile.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-247) · [LMX adapter: image.lm2:77041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77041) · [stb_herringbone_wang_tile.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-248) · [LMX adapter: image.lm2:77041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77041) · [stb_herringbone_wang_tile.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-248) · [LMX adapter: image.lm2:77041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77041)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_d6e525df10f9f125"></a>
## `stbhw_make_template`

generates a template image, assuming data is 3*w*h bytes long, RGB format

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `@stbhw_config` | Herringbone Wang-tile template configuration. † |
| `data` | `@uchar` | Output pixel buffer for the generated tile template. † |
| `w` | `int` | Image width in pixels. † |
| `h` | `int` | Image height in pixels. † |
| `stride_in_bytes` | `int` | Byte distance between consecutive image rows. † |

**LMX result type:** `int`.

```c
STBHW_EXTERN int stbhw_make_template ( stbhw_config * c , unsigned char * data , int w , int h , int stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbhw_make_template`](../image.lm2#L77066):**

```lm2
image\stb\stbhw_make_template(input_c input_data input_w input_h input_stride_in_bytes)
```

**Implementation in header:** [stb_herringbone_wang_tile.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-1184) · [LMX adapter: image.lm2:77054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77054)

Source: [stb_herringbone_wang_tile.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-250) · [LMX adapter: image.lm2:77054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77054) · [stb_herringbone_wang_tile.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-251) · [LMX adapter: image.lm2:77054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77054) · [stb_herringbone_wang_tile.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=en#line-251) · [LMX adapter: image.lm2:77054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77054)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_0648a58f911d6bc7"></a>
## `stbi_convert_iphone_png_to_rgb`

indicate whether we should process iphone images back to canonical format, or just pass them through "as-is"

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Whether to convert iPhone PNG pixel data to ordinary RGB ordering. † |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb ( int flag_true_if_should_convert )
```

**Native result:** `void`.

**Call shape [`stbi_convert_iphone_png_to_rgb`](../image.lm2#L75944):**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb(input_flag_true_if_should_convert)
```

**Implementation in header:** [stb_image.h:5082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5082) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

Source: [stb_image.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-577) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939) · [stb_image.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-579) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939) · [stb_image.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-579) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:579 (stb: stbi_convert_iphone_png_to_rgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-579) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)


<a id="method-capi_69a41aa08169ad1b"></a>
## `stbi_convert_iphone_png_to_rgb_thread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Whether to convert iPhone PNG pixel data to ordinary RGB ordering. † |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb_thread ( int flag_true_if_should_convert )
```

**Native result:** `void`.

**Call shape [`stbi_convert_iphone_png_to_rgb_thread`](../image.lm2#L75949):**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb_thread(input_flag_true_if_should_convert)
```

**Implementation in header:** [stb_image.h:5100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5100) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

Source: [stb_image.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-588) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939) · [stb_image.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-588) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:588 (stb: stbi_convert_iphone_png_to_rgb_thread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-588) · [LMX adapter: image.lm2:75939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75939)


<a id="method-capi_da7cb34b0f3634d0"></a>
## `stbi_convert_wchar_to_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | Destination UTF-8 byte buffer. † |
| `bufferlen` | `size_t` | Length or extent of the data referenced by `buffer`. † |
| `input` | `const: @wchar_t` | Input data consumed by the operation. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Native result:** `int`.

**Call shape [`stbi_convert_wchar_to_utf8`](../image.lm2#L76905):**

```lm2
image\stb\stbi_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
```

**Implementation in header:** [stb_image.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1389) · [LMX adapter: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

Source: [stb_image.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-479) · [LMX adapter: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896) · [stb_image.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-479) · [LMX adapter: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:479 (stb: stbi_convert_wchar_to_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-479) · [LMX adapter: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)


<a id="method-capi_9faf0fed717456d1"></a>
## `stbi_failure_reason`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
STBIDEF const char * stbi_failure_reason ( void )
```

**Native result:** `const char *`.

**Call shape [`stbi_failure_reason`](../image.lm2#L78034):**

```lm2
image\stb\stbi_failure_reason()
```

**Implementation in header:** [stb_image.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1033) · [LMX adapter: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78023)

Source: [stb_image.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-530) · [LMX adapter: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78023)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:530 (stb: stbi_failure_reason)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-530) · [LMX adapter: image.lm2:78023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78023)


<a id="method-capi_07b5de06ebbabf2a"></a>
## `stbi_flip_vertically_on_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flip_boolean` | `int` | Whether images are flipped vertically during writing. † |

```c
STBIWDEF void stbi_flip_vertically_on_write ( int flip_boolean )
```

**Native result:** `void`.

**Call shape [`stbi_flip_vertically_on_write`](../image.lm2#L75991):**

```lm2
image\stb\stbi_flip_vertically_on_write(input_flip_boolean)
```

**Implementation in header:** [stb_image_write.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-296) · [LMX adapter: image.lm2:75987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987)

Source: [stb_image_write.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-227) · [LMX adapter: image.lm2:75987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987) · [stb_image_write.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-227) · [LMX adapter: image.lm2:75987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75987)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_b1abc6016d0def3c"></a>
## `stbi_hdr_to_ldr_gamma`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gamma` | `float` | Gamma setting for HDR/LDR value conversion. † |

```c
STBIDEF void stbi_hdr_to_ldr_gamma ( float gamma )
```

**Native result:** `void`.

**Call shape [`stbi_hdr_to_ldr_gamma`](../image.lm2#L75916):**

```lm2
image\stb\stbi_hdr_to_ldr_gamma(input_gamma)
```

**Implementation in header:** [stb_image.h:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1644) · [LMX adapter: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

Source: [stb_image.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-510) · [LMX adapter: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:510 (stb: stbi_hdr_to_ldr_gamma)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-510) · [LMX adapter: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)


<a id="method-capi_0017123b4dd58aa7"></a>
## `stbi_hdr_to_ldr_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `scale` | `float` | Scaling factor for HDR/LDR value conversion. † |

```c
STBIDEF void stbi_hdr_to_ldr_scale ( float scale )
```

**Native result:** `void`.

**Call shape [`stbi_hdr_to_ldr_scale`](../image.lm2#L75929):**

```lm2
image\stb\stbi_hdr_to_ldr_scale(input_scale)
```

**Implementation in header:** [stb_image.h:1645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1645) · [LMX adapter: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75925)

Source: [stb_image.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-511) · [LMX adapter: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75925)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:511 (stb: stbi_hdr_to_ldr_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-511) · [LMX adapter: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75925)


<a id="method-capi_9f0f827715e7044d"></a>
## `stbi_image_free`

free the loaded image -- this is just free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `retval_from_stbi_load` | `@` | Image allocation previously returned by an stb image-loading function. † |

```c
STBIDEF void stbi_image_free ( void * retval_from_stbi_load )
```

**Native result:** `void`.

**Call shape [`stbi_image_free`](../image.lm2#L78091):**

```lm2
image\stb\stbi_image_free(input_retval_from_stbi_load)
```

**Implementation in header:** [stb_image.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1164) · [LMX adapter: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78086)

Source: [stb_image.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-532) · [LMX adapter: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78086) · [stb_image.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-533) · [LMX adapter: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78086) · [stb_image.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-533) · [LMX adapter: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78086)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:533 (stb: stbi_image_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-533) · [LMX adapter: image.lm2:78086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78086)


<a id="method-capi_924ba7fe92dcc409"></a>
## `stbi_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `comp` | `@int` | Number of components/channels reported or used for the image. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_info ( char const * filename , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Call shape [`stbi_info`](../image.lm2#L76335):**

```lm2
image\stb\stbi_info(input_filename input_x input_y input_comp)
```

**Implementation in header:** [stb_image.h:7449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7449) · [LMX adapter: image.lm2:76326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76326)

Source: [stb_image.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-564) · [LMX adapter: image.lm2:76326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76326)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:564 (stb: stbi_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-564) · [LMX adapter: image.lm2:76326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76326)


<a id="method-capi_8ffb8d0cef572122"></a>
## `stbi_info2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2 ( char const * filename )
```

**Native result:** `stbi_info_res`.

**Call shape [`stbi_info2`](../image.lm2#L75895):**

```lm2
image\stb\stbi_info2(input_filename)
```

**Implementation in header:** [stb_image.h:7470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7470) · [LMX adapter: image.lm2:75890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75890)

Source: [stb_image.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-553) · [LMX adapter: image.lm2:75890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75890)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:553 (stb: stbi_info2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-553) · [LMX adapter: image.lm2:75890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75890)


<a id="method-capi_ed6f87da2f145640"></a>
## `stbi_info2_from_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Callbacks that supply input data to the image decoder. † |
| `user` | `@` | Application context passed to the image-decoding callbacks. † |

**LMX result type:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `stbi_info_res`.

**Call shape [`stbi_info2_from_callbacks`](../image.lm2#L77135):**

```lm2
image\stb\stbi_info2_from_callbacks(input_clbk input_user)
```

**Implementation in header:** [stb_image.h:7542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7542) · [LMX adapter: image.lm2:77128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77128)

Source: [stb_image.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-550) · [LMX adapter: image.lm2:77128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77128)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:550 (stb: stbi_info2_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-550) · [LMX adapter: image.lm2:77128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77128)


<a id="method-capi_0965de590fb48fb2"></a>
## `stbi_info2_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2_from_file ( FILE * f )
```

**Native result:** `stbi_info_res`.

**Call shape [`stbi_info2_from_file`](../image.lm2#L78115):**

```lm2
image\stb\stbi_info2_from_file(input_f)
```

**Implementation in header:** [stb_image.h:7484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7484) · [LMX adapter: image.lm2:78110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78110)

Source: [stb_image.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-554) · [LMX adapter: image.lm2:78110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:554 (stb: stbi_info2_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-554) · [LMX adapter: image.lm2:78110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78110)


<a id="method-capi_208e4a6c1cac3d19"></a>
## `stbi_info2_from_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Encoded image bytes supplied from memory. † |
| `len` | `int` | Length of the encoded image input in bytes. † |

**LMX result type:** `stbi_info_res`.

```c
STBIDEF stbi_info_res stbi_info2_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `stbi_info_res`.

**Call shape [`stbi_info2_from_memory`](../image.lm2#L77232):**

```lm2
image\stb\stbi_info2_from_memory(input_buffer input_len)
```

**Implementation in header:** [stb_image.h:7535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7535) · [LMX adapter: image.lm2:77225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77225)

Source: [stb_image.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-549) · [LMX adapter: image.lm2:77225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77225) · [stb_image.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-549) · [LMX adapter: image.lm2:77225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:549 (stb: stbi_info2_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-549) · [LMX adapter: image.lm2:77225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77225)


<a id="method-capi_9c7079c3f82437d7"></a>
## `stbi_info_from_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Callbacks that supply input data to the image decoder. † |
| `user` | `@` | Application context passed to the image-decoding callbacks. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `comp` | `@int` | Number of components/channels reported or used for the image. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_info_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Call shape [`stbi_info_from_callbacks`](../image.lm2#L77151):**

```lm2
image\stb\stbi_info_from_callbacks(input_clbk input_user input_x input_y input_comp)
```

**Implementation in header:** [stb_image.h:7525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7525) · [LMX adapter: image.lm2:77140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77140)

Source: [stb_image.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-559) · [LMX adapter: image.lm2:77140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:559 (stb: stbi_info_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-559) · [LMX adapter: image.lm2:77140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77140)


<a id="method-capi_70315afc7cd80d80"></a>
## `stbi_info_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | C file stream used by the operation. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `comp` | `@int` | Number of components/channels reported or used for the image. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_info_from_file ( FILE * f , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Call shape [`stbi_info_from_file`](../image.lm2#L76502):**

```lm2
image\stb\stbi_info_from_file(input_f input_x input_y input_comp)
```

**Implementation in header:** [stb_image.h:7459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7459) · [LMX adapter: image.lm2:76493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76493)

Source: [stb_image.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-565) · [LMX adapter: image.lm2:76493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76493)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:565 (stb: stbi_info_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-565) · [LMX adapter: image.lm2:76493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76493)


<a id="method-capi_12797a4bed6a8c3c"></a>
## `stbi_info_from_memory`

get image dimensions & components without fully decoding (old api)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Encoded image bytes supplied from memory. † |
| `len` | `int` | Length of the encoded image input in bytes. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `comp` | `@int` | Number of components/channels reported or used for the image. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_info_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Call shape [`stbi_info_from_memory`](../image.lm2#L77249):**

```lm2
image\stb\stbi_info_from_memory(input_buffer input_len input_x input_y input_comp)
```

**Implementation in header:** [stb_image.h:7518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7518) · [LMX adapter: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77237)

Source: [stb_image.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-557) · [LMX adapter: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77237) · [stb_image.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-558) · [LMX adapter: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77237) · [stb_image.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-558) · [LMX adapter: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77237)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:558 (stb: stbi_info_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-558) · [LMX adapter: image.lm2:77237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77237)


<a id="method-capi_3889ece2565c1dea"></a>
## `stbi_is_16_bit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_is_16_bit ( char const * filename )
```

**Native result:** `int`.

**Call shape [`stbi_is_16_bit`](../image.lm2#L75881):**

```lm2
image\stb\stbi_is_16_bit(input_filename)
```

**Implementation in header:** [stb_image.h:7495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7495) · [LMX adapter: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75876)

Source: [stb_image.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-566) · [LMX adapter: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75876)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:566 (stb: stbi_is_16_bit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-566) · [LMX adapter: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75876)


<a id="method-capi_d373e22fe50229ee"></a>
## `stbi_is_16_bit_from_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Callbacks that supply input data to the image decoder. † |
| `user` | `@` | Application context passed to the image-decoding callbacks. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_is_16_bit_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `int`.

**Call shape [`stbi_is_16_bit_from_callbacks`](../image.lm2#L77118):**

```lm2
image\stb\stbi_is_16_bit_from_callbacks(input_clbk input_user)
```

**Implementation in header:** [stb_image.h:7558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7558) · [LMX adapter: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77111)

Source: [stb_image.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-561) · [LMX adapter: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:561 (stb: stbi_is_16_bit_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-561) · [LMX adapter: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77111)


<a id="method-capi_6360e5466c592f45"></a>
## `stbi_is_16_bit_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_is_16_bit_from_file ( FILE * f )
```

**Native result:** `int`.

**Call shape [`stbi_is_16_bit_from_file`](../image.lm2#L78101):**

```lm2
image\stb\stbi_is_16_bit_from_file(input_f)
```

**Implementation in header:** [stb_image.h:7505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7505) · [LMX adapter: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78096)

Source: [stb_image.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-567) · [LMX adapter: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78096)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:567 (stb: stbi_is_16_bit_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-567) · [LMX adapter: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78096)


<a id="method-capi_8bff1819179428f3"></a>
## `stbi_is_16_bit_from_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Encoded image bytes supplied from memory. † |
| `len` | `int` | Length of the encoded image input in bytes. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_is_16_bit_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `int`.

**Call shape [`stbi_is_16_bit_from_memory`](../image.lm2#L77215):**

```lm2
image\stb\stbi_is_16_bit_from_memory(input_buffer input_len)
```

**Implementation in header:** [stb_image.h:7549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-7549) · [LMX adapter: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77208)

Source: [stb_image.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-560) · [LMX adapter: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77208) · [stb_image.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-560) · [LMX adapter: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77208)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:560 (stb: stbi_is_16_bit_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-560) · [LMX adapter: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77208)


<a id="method-capi_5957a98128561320"></a>
## `stbi_is_hdr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_is_hdr ( char const * filename )
```

**Native result:** `int`.

**Call shape [`stbi_is_hdr`](../image.lm2#L75886):**

```lm2
image\stb\stbi_is_hdr(input_filename)
```

<a id="worked-capi_5957a98128561320"></a>
**LMX example · `stbi_is_hdr`**

Record the answer from `stbi_is_hdr` and count true results.

```lm2
int: matches := 0, flag := image\stb\stbi_is_hdr(filename)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [stb_image.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1592) · [LMX adapter: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75876)

Source: [stb_image.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-523) · [LMX adapter: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75876)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:523 (stb: stbi_is_hdr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-523) · [LMX adapter: image.lm2:75876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75876)


<a id="method-capi_8b9b91bed27dff0c"></a>
## `stbi_is_hdr_from_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Callbacks that supply input data to the image decoder. † |
| `user` | `@` | Application context passed to the image-decoding callbacks. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_is_hdr_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `int`.

**Call shape [`stbi_is_hdr_from_callbacks`](../image.lm2#L77124):**

```lm2
image\stb\stbi_is_hdr_from_callbacks(input_clbk input_user)
```

**Implementation in header:** [stb_image.h:1619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1619) · [LMX adapter: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77111)

Source: [stb_image.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-520) · [LMX adapter: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:520 (stb: stbi_is_hdr_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-520) · [LMX adapter: image.lm2:77111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77111)


<a id="method-capi_aab5484293591037"></a>
## `stbi_is_hdr_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_is_hdr_from_file ( FILE * f )
```

**Native result:** `int`.

**Call shape [`stbi_is_hdr_from_file`](../image.lm2#L78106):**

```lm2
image\stb\stbi_is_hdr_from_file(input_f)
```

**Implementation in header:** [stb_image.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1603) · [LMX adapter: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78096)

Source: [stb_image.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-524) · [LMX adapter: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78096)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:524 (stb: stbi_is_hdr_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-524) · [LMX adapter: image.lm2:78096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78096)


<a id="method-capi_8b38869fa315f23e"></a>
## `stbi_is_hdr_from_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Encoded image bytes supplied from memory. † |
| `len` | `int` | Length of the encoded image input in bytes. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_is_hdr_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `int`.

**Call shape [`stbi_is_hdr_from_memory`](../image.lm2#L77221):**

```lm2
image\stb\stbi_is_hdr_from_memory(input_buffer input_len)
```

**Implementation in header:** [stb_image.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1578) · [LMX adapter: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77208)

Source: [stb_image.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-521) · [LMX adapter: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77208) · [stb_image.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-521) · [LMX adapter: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77208)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:521 (stb: stbi_is_hdr_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-521) · [LMX adapter: image.lm2:77208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77208)


<a id="method-capi_e788f47e5c5540ce"></a>
## `stbi_ldr_to_hdr_gamma`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gamma` | `float` | Gamma setting for HDR/LDR value conversion. † |

```c
STBIDEF void stbi_ldr_to_hdr_gamma ( float gamma )
```

**Native result:** `void`.

**Call shape [`stbi_ldr_to_hdr_gamma`](../image.lm2#L75921):**

```lm2
image\stb\stbi_ldr_to_hdr_gamma(input_gamma)
```

**Implementation in header:** [stb_image.h:1638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1638) · [LMX adapter: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

Source: [stb_image.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-515) · [LMX adapter: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:515 (stb: stbi_ldr_to_hdr_gamma)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-515) · [LMX adapter: image.lm2:75912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75912)


<a id="method-capi_73d10a9ddf44a605"></a>
## `stbi_ldr_to_hdr_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `scale` | `float` | Scaling factor for HDR/LDR value conversion. † |

```c
STBIDEF void stbi_ldr_to_hdr_scale ( float scale )
```

**Native result:** `void`.

**Call shape [`stbi_ldr_to_hdr_scale`](../image.lm2#L75934):**

```lm2
image\stb\stbi_ldr_to_hdr_scale(input_scale)
```

**Implementation in header:** [stb_image.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1639) · [LMX adapter: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75925)

Source: [stb_image.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-516) · [LMX adapter: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75925)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:516 (stb: stbi_ldr_to_hdr_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-516) · [LMX adapter: image.lm2:75925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75925)


<a id="method-capi_ef4d228ee73a8300"></a>
## `stbi_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Call shape [`stbi_load`](../image.lm2#L76366):**

```lm2
image\stb\stbi_load(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1424) · [LMX adapter: image.lm2:76355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76355)

Source: [stb_image.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-469) · [LMX adapter: image.lm2:76355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76355)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:469 (stb: stbi_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-469) · [LMX adapter: image.lm2:76355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76355)


<a id="method-capi_f3d1c88d30a1d8ac"></a>
## `stbi_load_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_16 ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Call shape [`stbi_load_16`](../image.lm2#L76381):**

```lm2
image\stb\stbi_load_16(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1454) · [LMX adapter: image.lm2:76370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76370)

Source: [stb_image.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-491) · [LMX adapter: image.lm2:76370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76370)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:491 (stb: stbi_load_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-491) · [LMX adapter: image.lm2:76370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76370)


<a id="method-capi_52b404e7dfec095c"></a>
## `stbi_load_16_from_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Callbacks that supply input data to the image decoder. † |
| `user` | `@` | Application context passed to the image-decoding callbacks. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_16_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Call shape [`stbi_load_16_from_callbacks`](../image.lm2#L77203):**

```lm2
image\stb\stbi_load_16_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1474) · [LMX adapter: image.lm2:77190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77190)

Source: [stb_image.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-488) · [LMX adapter: image.lm2:77190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77190)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:488 (stb: stbi_load_16_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-488) · [LMX adapter: image.lm2:77190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77190)


<a id="method-capi_1a22a48a124f22b0"></a>
## `stbi_load_16_from_memory`

/////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Encoded image bytes supplied from memory. † |
| `len` | `int` | Length of the encoded image input in bytes. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_16_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Call shape [`stbi_load_16_from_memory`](../image.lm2#L77304):**

```lm2
image\stb\stbi_load_16_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

<details>
<summary>Details from the library documentation</summary>

16-bits-per-channel interface

</details>

**Implementation in header:** [stb_image.h:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1467) · [LMX adapter: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77290)

Source: [stb_image.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-482) · [LMX adapter: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77290) · [stb_image.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-487) · [LMX adapter: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77290) · [stb_image.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-487) · [LMX adapter: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77290)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:487 (stb: stbi_load_16_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-487) · [LMX adapter: image.lm2:77290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77290)


<a id="method-capi_63f4398042afd023"></a>
## `stbi_load_from_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Callbacks that supply input data to the image decoder. † |
| `user` | `@` | Application context passed to the image-decoding callbacks. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Call shape [`stbi_load_from_callbacks`](../image.lm2#L77186):**

```lm2
image\stb\stbi_load_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1491) · [LMX adapter: image.lm2:77173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77173)

Source: [stb_image.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-466) · [LMX adapter: image.lm2:77173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77173)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:466 (stb: stbi_load_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-466) · [LMX adapter: image.lm2:77173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77173)


<a id="method-capi_89715e7a5d12f9cc"></a>
## `stbi_load_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | C file stream used by the operation. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Call shape [`stbi_load_from_file`](../image.lm2#L76533):**

```lm2
image\stb\stbi_load_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1434) · [LMX adapter: image.lm2:76522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76522)

Source: [stb_image.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-470) · [LMX adapter: image.lm2:76522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76522)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:470 (stb: stbi_load_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-470) · [LMX adapter: image.lm2:76522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76522)


<a id="method-capi_93e91ba8166864dd"></a>
## `stbi_load_from_file_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | C file stream used by the operation. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@stbi_us`.

```c
STBIDEF stbi_us * stbi_load_from_file_16 ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Call shape [`stbi_load_from_file_16`](../image.lm2#L76548):**

```lm2
image\stb\stbi_load_from_file_16(input_f input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1444) · [LMX adapter: image.lm2:76537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76537)

Source: [stb_image.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-492) · [LMX adapter: image.lm2:76537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76537)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:492 (stb: stbi_load_from_file_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-492) · [LMX adapter: image.lm2:76537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76537)


<a id="method-capi_063ce5573bf961ee"></a>
## `stbi_load_from_memory`

/////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Encoded image bytes supplied from memory. † |
| `len` | `int` | Length of the encoded image input in bytes. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Call shape [`stbi_load_from_memory`](../image.lm2#L77286):**

```lm2
image\stb\stbi_load_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

<details>
<summary>Details from the library documentation</summary>

8-bits-per-channel interface

</details>

**Implementation in header:** [stb_image.h:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1484) · [LMX adapter: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77272)

Source: [stb_image.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-460) · [LMX adapter: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77272) · [stb_image.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-465) · [LMX adapter: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77272) · [stb_image.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-465) · [LMX adapter: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77272)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:465 (stb: stbi_load_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-465) · [LMX adapter: image.lm2:77272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77272)


<a id="method-capi_b5b10c442ca2b571"></a>
## `stbi_load_gif_from_memory`

for stbi_load_from_file, file pointer is left pointing immediately after image

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Encoded image bytes supplied from memory. † |
| `len` | `int` | Length of the encoded image input in bytes. † |
| `delays` | `@@int` | Result array receiving the display delays of the decoded GIF frames. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `z` | `@int` | Result location for the number of decoded GIF frames. † |
| `comp` | `@int` | Number of components/channels reported or used for the image. † |
| `req_comp` | `int` | Requested channel count of the decoded image. † |

**LMX result type:** `@stbi_uc`.

```c
STBIDEF stbi_uc * stbi_load_gif_from_memory ( stbi_uc const * buffer , int len , int * * delays , int * x , int * y , int * z , int * comp , int req_comp )
```

**Native result:** `stbi_uc *`.

**Call shape [`stbi_load_gif_from_memory`](../image.lm2#L77326):**

```lm2
image\stb\stbi_load_gif_from_memory(input_buffer input_len input_delays input_x input_y input_z input_comp input_req_comp)
```

**Implementation in header:** [stb_image.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1502) · [LMX adapter: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77309)

Source: [stb_image.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-471) · [LMX adapter: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77309) · [stb_image.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-475) · [LMX adapter: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77309) · [stb_image.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-475) · [LMX adapter: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77309)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:475 (stb: stbi_load_gif_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-475) · [LMX adapter: image.lm2:77309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77309)


<a id="method-capi_e47d197b591ac2dc"></a>
## `stbi_loadf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@float`.

```c
STBIDEF float * stbi_loadf ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Call shape [`stbi_loadf`](../image.lm2#L76351):**

```lm2
image\stb\stbi_loadf(input_filename input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1551) · [LMX adapter: image.lm2:76340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76340)

Source: [stb_image.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-504) · [LMX adapter: image.lm2:76340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76340)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:504 (stb: stbi_loadf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-504) · [LMX adapter: image.lm2:76340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76340)


<a id="method-capi_16e530e2fafb691d"></a>
## `stbi_loadf_from_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clbk` | `const: @stbi_io_callbacks` | Callbacks that supply input data to the image decoder. † |
| `user` | `@` | Application context passed to the image-decoding callbacks. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@float`.

```c
STBIDEF float * stbi_loadf_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Call shape [`stbi_loadf_from_callbacks`](../image.lm2#L77169):**

```lm2
image\stb\stbi_loadf_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1540) · [LMX adapter: image.lm2:77156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77156)

Source: [stb_image.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-501) · [LMX adapter: image.lm2:77156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77156)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:501 (stb: stbi_loadf_from_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-501) · [LMX adapter: image.lm2:77156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77156)


<a id="method-capi_8e39fc20fea207ce"></a>
## `stbi_loadf_from_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@FILE` | C file stream used by the operation. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@float`.

```c
STBIDEF float * stbi_loadf_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Call shape [`stbi_loadf_from_file`](../image.lm2#L76518):**

```lm2
image\stb\stbi_loadf_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
```

**Implementation in header:** [stb_image.h:1561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1561) · [LMX adapter: image.lm2:76507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76507)

Source: [stb_image.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-505) · [LMX adapter: image.lm2:76507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76507)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:505 (stb: stbi_loadf_from_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-505) · [LMX adapter: image.lm2:76507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76507)


<a id="method-capi_2ecb151984dd9342"></a>
## `stbi_loadf_from_memory`

/////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @stbi_uc` | Encoded image bytes supplied from memory. † |
| `len` | `int` | Length of the encoded image input in bytes. † |
| `x` | `@int` | Storage for the decoded image width. † |
| `y` | `@int` | Storage for the decoded image height. † |
| `channels_in_file` | `@int` | Number of components/channels reported or used for the image. † |
| `desired_channels` | `int` | Requested number of channels in the decoded image. † |

**LMX result type:** `@float`.

```c
STBIDEF float * stbi_loadf_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Call shape [`stbi_loadf_from_memory`](../image.lm2#L77268):**

```lm2
image\stb\stbi_loadf_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
```

<details>
<summary>Details from the library documentation</summary>

float-per-channel interface

</details>

**Implementation in header:** [stb_image.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1533) · [LMX adapter: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77254)

Source: [stb_image.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-495) · [LMX adapter: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77254) · [stb_image.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-500) · [LMX adapter: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77254) · [stb_image.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-500) · [LMX adapter: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77254)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:500 (stb: stbi_loadf_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-500) · [LMX adapter: image.lm2:77254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77254)


<a id="method-capi_f6a8bf57c199493f"></a>
## `stbi_set_flip_vertically_on_load`

flip the image vertically, so the first pixel in the output array is the bottom left

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Whether decoded images are flipped vertically. † |

```c
STBIDEF void stbi_set_flip_vertically_on_load ( int flag_true_if_should_flip )
```

**Native result:** `void`.

**Call shape [`stbi_set_flip_vertically_on_load`](../image.lm2#L75958):**

```lm2
image\stb\stbi_set_flip_vertically_on_load(input_flag_true_if_should_flip)
```

**Implementation in header:** [stb_image.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1179) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953)

Source: [stb_image.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-581) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953) · [stb_image.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-582) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953) · [stb_image.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-582) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:582 (stb: stbi_set_flip_vertically_on_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-582) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953)


<a id="method-capi_8aaf4d9f0d959019"></a>
## `stbi_set_flip_vertically_on_load_thread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Whether decoded images are flipped vertically. † |

```c
STBIDEF void stbi_set_flip_vertically_on_load_thread ( int flag_true_if_should_flip )
```

**Native result:** `void`.

**Call shape [`stbi_set_flip_vertically_on_load_thread`](../image.lm2#L75963):**

```lm2
image\stb\stbi_set_flip_vertically_on_load_thread(input_flag_true_if_should_flip)
```

**Implementation in header:** [stb_image.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1189) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953)

Source: [stb_image.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-589) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953) · [stb_image.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-589) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:589 (stb: stbi_set_flip_vertically_on_load_thread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-589) · [LMX adapter: image.lm2:75953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75953)


<a id="method-capi_fe812cfdf83974c7"></a>
## `stbi_set_unpremultiply_on_load`

for image formats that explicitly notate that they have premultiplied alpha, we just return the colors as stored in the file. set this flag to force unpremultiplication. results are undefined if the unpremultiply overflow.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Whether color channels premultiplied by alpha are converted back during loading. † |

```c
STBIDEF void stbi_set_unpremultiply_on_load ( int flag_true_if_should_unpremultiply )
```

**Native result:** `void`.

**Call shape [`stbi_set_unpremultiply_on_load`](../image.lm2#L75974):**

```lm2
image\stb\stbi_set_unpremultiply_on_load(input_flag_true_if_should_unpremultiply)
```

**Implementation in header:** [stb_image.h:5077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5077) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967)

Source: [stb_image.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-572) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967) · [stb_image.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-575) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967) · [stb_image.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-575) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:575 (stb: stbi_set_unpremultiply_on_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-575) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967)


<a id="method-capi_ef438d1748b09964"></a>
## `stbi_set_unpremultiply_on_load_thread`

as above, but only applies to images loaded on the thread that calls the function this function is only available if your compiler supports thread-local variables; calling it will fail to link if your compiler doesn't

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Whether color channels premultiplied by alpha are converted back during loading. † |

```c
STBIDEF void stbi_set_unpremultiply_on_load_thread ( int flag_true_if_should_unpremultiply )
```

**Native result:** `void`.

**Call shape [`stbi_set_unpremultiply_on_load_thread`](../image.lm2#L75983):**

```lm2
image\stb\stbi_set_unpremultiply_on_load_thread(input_flag_true_if_should_unpremultiply)
```

**Implementation in header:** [stb_image.h:5094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5094) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967)

Source: [stb_image.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-584) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967) · [stb_image.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-587) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967) · [stb_image.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-587) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:587 (stb: stbi_set_unpremultiply_on_load_thread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-587) · [LMX adapter: image.lm2:75967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75967)


<a id="method-capi_e7dac00cd0de75cd"></a>
## `stbi_write_bmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_bmp ( char const * filename , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Call shape [`stbi_write_bmp`](../image.lm2#L76162):**

```lm2
image\stb\stbi_write_bmp(input_filename input_w input_h input_comp input_data)
```

**Implementation in header:** [stb_image_write.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-624) · [LMX adapter: image.lm2:76151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76151)

Source: [stb_image_write.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-199) · [LMX adapter: image.lm2:76151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_fe87935f800455ea"></a>
## `stbi_write_bmp_strided`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_bmp_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbi_write_bmp_strided`](../image.lm2#L76207):**

```lm2
image\stb\stbi_write_bmp_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

**Implementation in header:** [stb_image_write.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-613) · [LMX adapter: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

Source: [stb_image_write.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-204) · [LMX adapter: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_196ddfa85b99d7ce"></a>
## `stbi_write_bmp_strided_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_bmp_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbi_write_bmp_strided_to_func`](../image.lm2#L77432):**

```lm2
image\stb\stbi_write_bmp_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

**Implementation in header:** [stb_image_write.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-599) · [LMX adapter: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

Source: [stb_image_write.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-222) · [LMX adapter: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_135b6d9467943518"></a>
## `stbi_write_bmp_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_bmp_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Call shape [`stbi_write_bmp_to_func`](../image.lm2#L77382):**

```lm2
image\stb\stbi_write_bmp_to_func(input_func input_context input_w input_h input_comp input_data)
```

**Implementation in header:** [stb_image_write.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-607) · [LMX adapter: image.lm2:77369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77369)

Source: [stb_image_write.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-217) · [LMX adapter: image.lm2:77369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77369)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_3abea94ea4efe8b4"></a>
## `stbi_write_hdr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @float` | Image pixels supplied to the image writer. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_hdr ( char const * filename , int w , int h , int comp , const float * data )
```

**Native result:** `int`.

**Call shape [`stbi_write_hdr`](../image.lm2#L76128):**

```lm2
image\stb\stbi_write_hdr(input_filename input_w input_h input_comp input_data)
```

**Implementation in header:** [stb_image_write.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-972) · [LMX adapter: image.lm2:76117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76117)

Source: [stb_image_write.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-201) · [LMX adapter: image.lm2:76117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_2150fc436d2c35e5"></a>
## `stbi_write_hdr_strided`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @float` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_hdr_strided ( char const * filename , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbi_write_hdr_strided`](../image.lm2#L76146):**

```lm2
image\stb\stbi_write_hdr_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

**Implementation in header:** [stb_image_write.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-961) · [LMX adapter: image.lm2:76133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76133)

Source: [stb_image_write.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-206) · [LMX adapter: image.lm2:76133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_168e7d846adbfff3"></a>
## `stbi_write_hdr_strided_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @float` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_hdr_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbi_write_hdr_strided_to_func`](../image.lm2#L77364):**

```lm2
image\stb\stbi_write_hdr_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

**Implementation in header:** [stb_image_write.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-946) · [LMX adapter: image.lm2:77349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77349)

Source: [stb_image_write.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-224) · [LMX adapter: image.lm2:77349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77349)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_10df3bd1855df4b9"></a>
## `stbi_write_hdr_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @float` | Image pixels supplied to the image writer. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_hdr_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data )
```

**Native result:** `int`.

**Call shape [`stbi_write_hdr_to_func`](../image.lm2#L77344):**

```lm2
image\stb\stbi_write_hdr_to_func(input_func input_context input_w input_h input_comp input_data)
```

**Implementation in header:** [stb_image_write.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-954) · [LMX adapter: image.lm2:77331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77331)

Source: [stb_image_write.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-219) · [LMX adapter: image.lm2:77331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77331)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4ce20466e35d80b5"></a>
## `stbi_write_jpg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `x` | `int` | Width of the JPEG input image in pixels. † |
| `y` | `int` | Height of the JPEG input image in pixels. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `quality` | `int` | Requested JPEG encoding quality. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_jpg ( char const * filename , int x , int y , int comp , const void * data , int quality )
```

**Native result:** `int`.

**Call shape [`stbi_write_jpg`](../image.lm2#L76189):**

```lm2
image\stb\stbi_write_jpg(input_filename input_x input_y input_comp input_data input_quality)
```

**Implementation in header:** [stb_image_write.h:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1825) · [LMX adapter: image.lm2:76176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76176)

Source: [stb_image_write.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-202) · [LMX adapter: image.lm2:76176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76176) · [stb_image_write.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-202) · [LMX adapter: image.lm2:76176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76176)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_51941b5f51f8bb98"></a>
## `stbi_write_jpg_strided`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `x` | `int` | Width of the JPEG input image in pixels. † |
| `y` | `int` | Height of the JPEG input image in pixels. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |
| `quality` | `int` | Requested JPEG encoding quality. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_jpg_strided ( char const * filename , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Native result:** `int`.

**Call shape [`stbi_write_jpg_strided`](../image.lm2#L76247):**

```lm2
image\stb\stbi_write_jpg_strided(input_filename input_x input_y input_comp input_data input_stride_in_bytes input_quality)
```

**Implementation in header:** [stb_image_write.h:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1814) · [LMX adapter: image.lm2:76232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76232)

Source: [stb_image_write.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-207) · [LMX adapter: image.lm2:76232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76232) · [stb_image_write.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-207) · [LMX adapter: image.lm2:76232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76232)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a74df54f1ea5e88f"></a>
## `stbi_write_jpg_strided_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `x` | `int` | Width of the JPEG input image in pixels. † |
| `y` | `int` | Height of the JPEG input image in pixels. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |
| `quality` | `int` | Requested JPEG encoding quality. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_jpg_strided_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Native result:** `int`.

**Call shape [`stbi_write_jpg_strided_to_func`](../image.lm2#L77476):**

```lm2
image\stb\stbi_write_jpg_strided_to_func(input_func input_context input_x input_y input_comp input_data input_stride_in_bytes input_quality)
```

**Implementation in header:** [stb_image_write.h:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1800) · [LMX adapter: image.lm2:77459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77459)

Source: [stb_image_write.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-225) · [LMX adapter: image.lm2:77459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77459) · [stb_image_write.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-225) · [LMX adapter: image.lm2:77459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77459)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_0882fbcc24af6f94"></a>
## `stbi_write_jpg_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `x` | `int` | Width of the JPEG input image in pixels. † |
| `y` | `int` | Height of the JPEG input image in pixels. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `quality` | `int` | Requested JPEG encoding quality. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_jpg_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , int quality )
```

**Native result:** `int`.

**Call shape [`stbi_write_jpg_to_func`](../image.lm2#L77412):**

```lm2
image\stb\stbi_write_jpg_to_func(input_func input_context input_x input_y input_comp input_data input_quality)
```

**Implementation in header:** [stb_image_write.h:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1808) · [LMX adapter: image.lm2:77397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77397)

Source: [stb_image_write.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-220) · [LMX adapter: image.lm2:77397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77397) · [stb_image_write.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-220) · [LMX adapter: image.lm2:77397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77397)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_76cc157f49b4c6ed"></a>
## `stbi_write_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_png ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbi_write_png`](../image.lm2#L76217):**

```lm2
image\stb\stbi_write_png(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

**Implementation in header:** [stb_image_write.h:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1403) · [LMX adapter: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

Source: [stb_image_write.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-198) · [LMX adapter: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_cd058da881dd03c8"></a>
## `stbi_write_png_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_png_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbi_write_png_to_func`](../image.lm2#L77443):**

```lm2
image\stb\stbi_write_png_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

**Implementation in header:** [stb_image_write.h:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-1419) · [LMX adapter: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

Source: [stb_image_write.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-216) · [LMX adapter: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_0148f501eb511ee9"></a>
## `stbi_write_tga`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_tga ( char const * filename , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Call shape [`stbi_write_tga`](../image.lm2#L76171):**

```lm2
image\stb\stbi_write_tga(input_filename input_w input_h input_comp input_data)
```

**Implementation in header:** [stb_image_write.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-737) · [LMX adapter: image.lm2:76151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76151)

Source: [stb_image_write.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-200) · [LMX adapter: image.lm2:76151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_2f0fb5a827958057"></a>
## `stbi_write_tga_strided`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_tga_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbi_write_tga_strided`](../image.lm2#L76227):**

```lm2
image\stb\stbi_write_tga_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
```

**Implementation in header:** [stb_image_write.h:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-726) · [LMX adapter: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

Source: [stb_image_write.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-205) · [LMX adapter: image.lm2:76194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76194)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4ab832acd61d92df"></a>
## `stbi_write_tga_strided_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |
| `stride_in_bytes` | `ptrdiff_t` | Distance in bytes between adjacent image rows. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_tga_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape [`stbi_write_tga_strided_to_func`](../image.lm2#L77454):**

```lm2
image\stb\stbi_write_tga_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
```

**Implementation in header:** [stb_image_write.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-712) · [LMX adapter: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

Source: [stb_image_write.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-223) · [LMX adapter: image.lm2:77417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77417)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_d19eab730276fe09"></a>
## `stbi_write_tga_to_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `@stbi_write_func` | Callback receiving the encoded image output. † |
| `context` | `@` | Application context passed to the image-writing callback. † |
| `w` | `int` | Width of the image processed by this operation. † |
| `h` | `int` | Height of the image processed by this operation. † |
| `comp` | `int` | Number of components/channels reported or used for the image. † |
| `data` | `const: @` | Image pixels supplied to the image writer. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbi_write_tga_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Call shape [`stbi_write_tga_to_func`](../image.lm2#L77392):**

```lm2
image\stb\stbi_write_tga_to_func(input_func input_context input_w input_h input_comp input_data)
```

**Implementation in header:** [stb_image_write.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-720) · [LMX adapter: image.lm2:77369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77369)

Source: [stb_image_write.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-218) · [LMX adapter: image.lm2:77369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77369)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a9e633ae3dc3039a"></a>
## `stbi_zlib_decode_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obuffer` | `@char` | Destination buffer for decompressed bytes. † |
| `olen` | `int` | Capacity of the decompression destination buffer. † |
| `ibuffer` | `const: @char` | Compressed zlib or raw DEFLATE input bytes. † |
| `ilen` | `int` | Length of the compressed input in bytes. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_zlib_decode_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Native result:** `int`.

**Call shape [`stbi_zlib_decode_buffer`](../image.lm2#L76883):**

```lm2
image\stb\stbi_zlib_decode_buffer(input_obuffer input_olen input_ibuffer input_ilen)
```

Source: [stb_image.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-596) · [LMX adapter: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76872) · [stb_image.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-596) · [LMX adapter: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76872)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:596 (stb: stbi_zlib_decode_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-596) · [LMX adapter: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76872)


<a id="method-capi_6769853cc17a587f"></a>
## `stbi_zlib_decode_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @char` | Compressed zlib or raw DEFLATE input bytes. † |
| `len` | `int` | Length of the compressed input in bytes. † |
| `outlen` | `@int` | Result location for the number of decompressed bytes. † |

**LMX result type:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc ( const char * buffer , int len , int * outlen )
```

**Native result:** `char *`.

**Call shape [`stbi_zlib_decode_malloc`](../image.lm2#L76294):**

```lm2
image\stb\stbi_zlib_decode_malloc(input_buffer input_len input_outlen)
```

Source: [stb_image.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-595) · [LMX adapter: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76285) · [stb_image.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-595) · [LMX adapter: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76285)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:595 (stb: stbi_zlib_decode_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-595) · [LMX adapter: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76285)


<a id="method-capi_ea955e0063a4c42e"></a>
## `stbi_zlib_decode_malloc_guesssize`

ZLIB client - used by PNG, available for other purposes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @char` | Compressed zlib or raw DEFLATE input bytes. † |
| `len` | `int` | Length of the compressed input in bytes. † |
| `initial_size` | `int` | Initial allocation size used for the growing decompression buffer. † |
| `outlen` | `@int` | Result location for the number of decompressed bytes. † |

**LMX result type:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize ( const char * buffer , int len , int initial_size , int * outlen )
```

**Native result:** `char *`.

**Call shape [`stbi_zlib_decode_malloc_guesssize`](../image.lm2#L76263):**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize(input_buffer input_len input_initial_size input_outlen)
```

<a id="worked-capi_ea955e0063a4c42e"></a>
**LMX example · `stbi_zlib_decode_malloc_guesssize`**

Save the address returned by `stbi_zlib_decode_malloc_guesssize` and check it before accessing the data.

```lm2
@char: address := image\stb\stbi_zlib_decode_malloc_guesssize(buffer len initial_size outlen)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [stb_image.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-4600) · [LMX adapter: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76252)

Source: [stb_image.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-591) · [LMX adapter: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76252) · [stb_image.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-593) · [LMX adapter: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76252) · [stb_image.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-593) · [LMX adapter: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76252)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:593 (stb: stbi_zlib_decode_malloc_guesssize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-593) · [LMX adapter: image.lm2:76252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76252)


<a id="method-capi_c66a0c5218e9642b"></a>
## `stbi_zlib_decode_malloc_guesssize_headerflag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @char` | Compressed zlib or raw DEFLATE input bytes. † |
| `len` | `int` | Length of the compressed input in bytes. † |
| `initial_size` | `int` | Initial allocation size used for the growing decompression buffer. † |
| `outlen` | `@int` | Result location for the number of decompressed bytes. † |
| `parse_header` | `int` | Whether the decoder parses a zlib header around the DEFLATE stream. † |

**LMX result type:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize_headerflag ( const char * buffer , int len , int initial_size , int * outlen , int parse_header )
```

**Native result:** `char *`.

**Call shape [`stbi_zlib_decode_malloc_guesssize_headerflag`](../image.lm2#L76280):**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(input_buffer input_len input_initial_size input_outlen input_parse_header)
```

**Implementation in header:** [stb_image.h:4621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-4621) · [LMX adapter: image.lm2:76268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76268)

Source: [stb_image.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-594) · [LMX adapter: image.lm2:76268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76268) · [stb_image.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-594) · [LMX adapter: image.lm2:76268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76268)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:594 (stb: stbi_zlib_decode_malloc_guesssize_headerflag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-594) · [LMX adapter: image.lm2:76268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76268)


<a id="method-capi_8762bef6a229dccd"></a>
## `stbi_zlib_decode_noheader_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obuffer` | `@char` | Destination buffer for decompressed bytes. † |
| `olen` | `int` | Capacity of the decompression destination buffer. † |
| `ibuffer` | `const: @char` | Compressed zlib or raw DEFLATE input bytes. † |
| `ilen` | `int` | Length of the compressed input in bytes. † |

**LMX result type:** `int`.

```c
STBIDEF int stbi_zlib_decode_noheader_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Native result:** `int`.

**Call shape [`stbi_zlib_decode_noheader_buffer`](../image.lm2#L76891):**

```lm2
image\stb\stbi_zlib_decode_noheader_buffer(input_obuffer input_olen input_ibuffer input_ilen)
```

**Implementation in header:** [stb_image.h:4664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-4664) · [LMX adapter: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76872)

Source: [stb_image.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-599) · [LMX adapter: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76872) · [stb_image.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-599) · [LMX adapter: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76872)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:599 (stb: stbi_zlib_decode_noheader_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-599) · [LMX adapter: image.lm2:76872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76872)


<a id="method-capi_c9689ef6f7256d9e"></a>
## `stbi_zlib_decode_noheader_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @char` | Compressed zlib or raw DEFLATE input bytes. † |
| `len` | `int` | Length of the compressed input in bytes. † |
| `outlen` | `@int` | Result location for the number of decompressed bytes. † |

**LMX result type:** `@char`.

```c
STBIDEF char * stbi_zlib_decode_noheader_malloc ( const char * buffer , int len , int * outlen )
```

**Native result:** `char *`.

**Call shape [`stbi_zlib_decode_noheader_malloc`](../image.lm2#L76301):**

```lm2
image\stb\stbi_zlib_decode_noheader_malloc(input_buffer input_len input_outlen)
```

Source: [stb_image.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-598) · [LMX adapter: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76285) · [stb_image.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-598) · [LMX adapter: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76285)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_image.h:598 (stb: stbi_zlib_decode_noheader_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-598) · [LMX adapter: image.lm2:76285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76285)


<a id="method-capi_3af6b0963c29cc16"></a>
## `stbir_build_samplers`

===============================================================

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_build_samplers ( STBIR_RESIZE * resize )
```

**Native result:** `int`.

**Call shape [`stbir_build_samplers`](../image.lm2#L78126):**

```lm2
image\stb\stbir_build_samplers(input_resize)
```

<a id="worked-capi_3af6b0963c29cc16"></a>
**LMX example · `stbir_build_samplers`**

Compare the result of `stbir_build_samplers` with a reference value `expected` of the same type.

```lm2
int: observed := image\stb\stbir_build_samplers(resize), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

===============================================================
You can call build_samplers to prebuild all the internal data we need to resample.
Then, if you call resize_extended many times with the same resize, you only pay the
cost once.
If you do call build_samplers, you MUST call free_samplers eventually.
--------------------------------

This builds the samplers and does one allocation

</details>

**Implementation in header:** [stb_image_resize2.h:10019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10019) · [LMX adapter: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78120)

Source: [stb_image_resize2.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-746) · [LMX adapter: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78120) · [stb_image_resize2.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-757) · [LMX adapter: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_0153428a8ff2c4e0"></a>
## `stbir_build_samplers_with_splits`

=============================================================== Use these functions for multithreading. 1) You call stbir_build_samplers_with_splits first on the main thread 2) Then stbir_resize_extended_split on each thread 3) stbir_free_samplers when done on the main thread --------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `try_splits` | `int` | Requested work-split count considered when building the resize samplers. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_build_samplers_with_splits ( STBIR_RESIZE * resize , int try_splits )
```

**Native result:** `int`.

**Call shape [`stbir_build_samplers_with_splits`](../image.lm2#L76680):**

```lm2
image\stb\stbir_build_samplers_with_splits(input_resize input_try_splits)
```

<details>
<summary>Details from the library documentation</summary>

This will build samplers for threading.
You can pass in the number of threads you'd like to use (try_splits).
It returns the number of splits (threads) that you can call it with.
It might be less: when the image can't be split up that many ways, or when
the build's estimate says more threads wouldn't help.

</details>

**Implementation in header:** [stb_image_resize2.h:10003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10003) · [LMX adapter: image.lm2:76670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76670)

Source: [stb_image_resize2.h:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-768) · [LMX adapter: image.lm2:76670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76670) · [stb_image_resize2.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-781) · [LMX adapter: image.lm2:76670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76670) · [stb_image_resize2.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-781) · [LMX adapter: image.lm2:76670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76670)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4aef9a118ed58a70"></a>
## `stbir_free_samplers`

You MUST call this, if you call stbir_build_samplers or stbir_build_samplers_with_splits

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |

```c
STBIRDEF void stbir_free_samplers ( STBIR_RESIZE * resize )
```

**Native result:** `void`.

**Call shape [`stbir_free_samplers`](../image.lm2#L78140):**

```lm2
image\stb\stbir_free_samplers(input_resize)
```

**Implementation in header:** [stb_image_resize2.h:9993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9993) · [LMX adapter: image.lm2:78135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78135)

Source: [stb_image_resize2.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-759) · [LMX adapter: image.lm2:78135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78135) · [stb_image_resize2.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-760) · [LMX adapter: image.lm2:78135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78135)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_b014bfb1105a2983"></a>
## `stbir_resize`

medium api

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_pixels` | `const: @` | Pixel data of the image being processed. † |
| `input_w` | `int` | Width of the image processed by this operation. † |
| `input_h` | `int` | Height of the image processed by this operation. † |
| `input_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `output_pixels` | `@` | Pixel data of the image being processed. † |
| `output_w` | `int` | Width of the image processed by this operation. † |
| `output_h` | `int` | Height of the image processed by this operation. † |
| `output_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `pixel_layout` | `stbir_pixel_layout` | Channel arrangement and alpha layout of the pixels. † |
| `data_type` | `stbir_datatype` | Numeric representation of each pixel component. † |
| `edge` | `stbir_edge` | Boundary-handling mode used during image resampling. † |
| `filter` | `stbir_filter` | Resampling filter selected for the resize. † |

**LMX result type:** `@`.

```c
STBIRDEF void * stbir_resize ( const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type , stbir_edge edge , stbir_filter filter )
```

**Native result:** `void *`.

**Call shape [`stbir_resize`](../image.lm2#L76474):**

```lm2
image\stb\stbir_resize(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type input_edge input_filter)
```

**Implementation in header:** [stb_image_resize2.h:10186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10186) · [LMX adapter: image.lm2:76448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76448)

Source: [stb_image_resize2.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-601) · [LMX adapter: image.lm2:76448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76448) · [stb_image_resize2.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-602) · [LMX adapter: image.lm2:76448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76448) · [stb_image_resize2.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-602) · [LMX adapter: image.lm2:76448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76448)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1188ed2139a37eec"></a>
## `stbir_resize_build_profile_info`

use after calling stbir_resize_extended (or stbir_build_samplers or stbir_build_samplers_with_splits)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Result structure receiving resize timing/profile information. † |
| `resize` | `const: @STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |

```c
STBIRDEF void stbir_resize_build_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

**Native result:** `void`.

**Call shape [`stbir_resize_build_profile_info`](../image.lm2#L76587):**

```lm2
image\stb\stbir_resize_build_profile_info(input_out_info input_resize)
```

**Implementation in header:** [stb_image_resize2.h:10198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10198) · [LMX adapter: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76580)

Source: [stb_image_resize2.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-875) · [LMX adapter: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76580) · [stb_image_resize2.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-876) · [LMX adapter: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76580) · [stb_image_resize2.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-876) · [LMX adapter: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76580)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_e256e4651278c9a2"></a>
## `stbir_resize_extended`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_resize_extended ( STBIR_RESIZE * resize )
```

**Native result:** `int`.

**Call shape [`stbir_resize_extended`](../image.lm2#L78131):**

```lm2
image\stb\stbir_resize_extended(input_resize)
```

<a id="worked-capi_e256e4651278c9a2"></a>
**LMX example · `stbir_resize_extended`**

Compare the result of `stbir_resize_extended` with a reference value `expected` of the same type.

```lm2
int: observed := image\stb\stbir_resize_extended(resize), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [stb_image_resize2.h:10024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10024) · [LMX adapter: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78120)

Source: [stb_image_resize2.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-765) · [LMX adapter: image.lm2:78120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_815bd6999038b718"></a>
## `stbir_resize_extended_profile_info`

use after calling stbir_resize_extended

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Result structure receiving resize timing/profile information. † |
| `resize` | `const: @STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |

```c
STBIRDEF void stbir_resize_extended_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

**Native result:** `void`.

**Call shape [`stbir_resize_extended_profile_info`](../image.lm2#L76594):**

```lm2
image\stb\stbir_resize_extended_profile_info(input_out_info input_resize)
```

**Implementation in header:** [stb_image_resize2.h:10250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10250) · [LMX adapter: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76580)

Source: [stb_image_resize2.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-878) · [LMX adapter: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76580) · [stb_image_resize2.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-879) · [LMX adapter: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76580) · [stb_image_resize2.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-879) · [LMX adapter: image.lm2:76580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76580)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_03897341e6f0702f"></a>
## `stbir_resize_extended_split`

This function does a split of the resizing (you call this fuction for each split, on multiple threads). A split is a piece of the output resize pixel space.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `split_start` | `int` | Index of the first resize work split to process. † |
| `split_count` | `int` | Number of consecutive resize work splits to process. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_resize_extended_split ( STBIR_RESIZE * resize , int split_start , int split_count )
```

**Native result:** `int`.

**Call shape [`stbir_resize_extended_split`](../image.lm2#L76695):**

```lm2
image\stb\stbir_resize_extended_split(input_resize input_split_start input_split_count)
```

<details>
<summary>Details from the library documentation</summary>

Note that you MUST call stbir_build_samplers_with_splits before stbir_resize_extended_split!

Usually, you will always call stbir_resize_extended_split with split_start as the thread_index
and "1" for the split_count.
But, if you have a weird situation where you MIGHT want 8 threads, but sometimes
only 4 threads, you can use 0,2,4,6 for the split_start's and use "2" for the
split_count each time to turn in into a 4 thread resize. (This is unusual).

</details>

**Implementation in header:** [stb_image_resize2.h:10062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10062) · [LMX adapter: image.lm2:76685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76685)

Source: [stb_image_resize2.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-783) · [LMX adapter: image.lm2:76685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76685) · [stb_image_resize2.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-794) · [LMX adapter: image.lm2:76685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76685) · [stb_image_resize2.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-794) · [LMX adapter: image.lm2:76685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76685)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_ff6fed144300de9e"></a>
## `stbir_resize_float_linear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_pixels` | `const: @float` | Pixel data of the image being processed. † |
| `input_w` | `int` | Width of the image processed by this operation. † |
| `input_h` | `int` | Height of the image processed by this operation. † |
| `input_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `output_pixels` | `@float` | Pixel data of the image being processed. † |
| `output_w` | `int` | Width of the image processed by this operation. † |
| `output_h` | `int` | Height of the image processed by this operation. † |
| `output_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `pixel_type` | `stbir_pixel_layout` | Channel arrangement and alpha layout of the pixels. † |

**LMX result type:** `@float`.

```c
STBIRDEF float * stbir_resize_float_linear ( const float * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , float * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Native result:** `float *`.

**Call shape [`stbir_resize_float_linear`](../image.lm2#L76405):**

```lm2
image\stb\stbir_resize_float_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

**Implementation in header:** [stb_image_resize2.h:10176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10176) · [LMX adapter: image.lm2:76386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76386)

Source: [stb_image_resize2.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-549) · [LMX adapter: image.lm2:76386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76386) · [stb_image_resize2.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-549) · [LMX adapter: image.lm2:76386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76386)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1fe61da615a9aed5"></a>
## `stbir_resize_init`

extended complexity api

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `input_pixels` | `const: @` | Pixel data of the image being processed. † |
| `input_w` | `int` | Width of the image processed by this operation. † |
| `input_h` | `int` | Height of the image processed by this operation. † |
| `input_stride_in_bytes` | `stbir_int64` | stride can be zero |
| `output_pixels` | `@` | Pixel data of the image being processed. † |
| `output_w` | `int` | Width of the image processed by this operation. † |
| `output_h` | `int` | Height of the image processed by this operation. † |
| `output_stride_in_bytes` | `stbir_int64` | stride can be zero |
| `pixel_layout` | `stbir_pixel_layout` | Channel arrangement and alpha layout of the pixels. † |
| `data_type` | `stbir_datatype` | Numeric representation of each pixel component. † |

```c
STBIRDEF void stbir_resize_init ( STBIR_RESIZE * resize , const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type )
```

**Native result:** `void`.

**Call shape [`stbir_resize_init`](../image.lm2#L76637):**

```lm2
image\stb\stbir_resize_init(input_resize input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type)
```

<details>
<summary>Details from the library documentation</summary>

First off, you must ALWAYS call stbir_resize_init on your resize structure before any of the other calls!

</details>

**Implementation in header:** [stb_image_resize2.h:9731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9731) · [LMX adapter: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76614)

Source: [stb_image_resize2.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-684) · [LMX adapter: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76614) · [stb_image_resize2.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-688) · [LMX adapter: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76614) · [stb_image_resize2.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-688) · [LMX adapter: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76614) · [stb_image_resize2.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-689) · [LMX adapter: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76614) · [stb_image_resize2.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-690) · [LMX adapter: image.lm2:76614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76614)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_8fb79974020cb91d"></a>
## `stbir_resize_split_profile_info`

use after calling stbir_resize_extended_split

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_info` | `@STBIR_PROFILE_INFO` | Result structure receiving resize timing/profile information. † |
| `resize` | `const: @STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `split_start` | `int` | Index of the first resize work split to process. † |
| `split_num` | `int` | Index of the resize work split whose profile is requested. † |

```c
STBIRDEF void stbir_resize_split_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize , int split_start , int split_num )
```

**Native result:** `void`.

**Call shape [`stbir_resize_split_profile_info`](../image.lm2#L76609):**

```lm2
image\stb\stbir_resize_split_profile_info(input_out_info input_resize input_split_start input_split_num)
```

**Implementation in header:** [stb_image_resize2.h:10212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10212) · [LMX adapter: image.lm2:76599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76599)

Source: [stb_image_resize2.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-881) · [LMX adapter: image.lm2:76599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76599) · [stb_image_resize2.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-882) · [LMX adapter: image.lm2:76599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76599) · [stb_image_resize2.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-882) · [LMX adapter: image.lm2:76599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76599)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1819c98f201f7a77"></a>
## `stbir_resize_uint8_linear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_pixels` | `const: @uchar` | Pixel data of the image being processed. † |
| `input_w` | `int` | Width of the image processed by this operation. † |
| `input_h` | `int` | Height of the image processed by this operation. † |
| `input_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `output_pixels` | `@uchar` | Pixel data of the image being processed. † |
| `output_w` | `int` | Width of the image processed by this operation. † |
| `output_h` | `int` | Height of the image processed by this operation. † |
| `output_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `pixel_type` | `stbir_pixel_layout` | Channel arrangement and alpha layout of the pixels. † |

**LMX result type:** `@uchar`.

```c
STBIRDEF unsigned char * stbir_resize_uint8_linear ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Native result:** `unsigned char *`.

**Call shape [`stbir_resize_uint8_linear`](../image.lm2#L76429):**

```lm2
image\stb\stbir_resize_uint8_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

**Implementation in header:** [stb_image_resize2.h:10157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10157) · [LMX adapter: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76410)

Source: [stb_image_resize2.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-545) · [LMX adapter: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76410) · [stb_image_resize2.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-545) · [LMX adapter: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76410)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_3d54da49d518a8c2"></a>
## `stbir_resize_uint8_srgb`

=============================================================== Simple-complexity API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_pixels` | `const: @uchar` | Pixel data of the image being processed. † |
| `input_w` | `int` | Width of the image processed by this operation. † |
| `input_h` | `int` | Height of the image processed by this operation. † |
| `input_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `output_pixels` | `@uchar` | Pixel data of the image being processed. † |
| `output_w` | `int` | Width of the image processed by this operation. † |
| `output_h` | `int` | Height of the image processed by this operation. † |
| `output_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `pixel_type` | `stbir_pixel_layout` | Channel arrangement and alpha layout of the pixels. † |

**LMX result type:** `@uchar`.

```c
STBIRDEF unsigned char * stbir_resize_uint8_srgb ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Native result:** `unsigned char *`.

**Call shape [`stbir_resize_uint8_srgb`](../image.lm2#L76443):**

```lm2
image\stb\stbir_resize_uint8_srgb(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
```

<details>
<summary>Details from the library documentation</summary>

If output_pixels is NULL (0), then we will allocate the buffer and return it to you.
--------------------------------

</details>

**Implementation in header:** [stb_image_resize2.h:10166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-10166) · [LMX adapter: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76410)

Source: [stb_image_resize2.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-535) · [LMX adapter: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76410) · [stb_image_resize2.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-541) · [LMX adapter: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76410) · [stb_image_resize2.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-541) · [LMX adapter: image.lm2:76410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76410)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_08200c0bdf2b84ca"></a>
## `stbir_set_buffer_ptrs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `input_pixels` | `const: @` | Pixel data of the image being processed. † |
| `input_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |
| `output_pixels` | `@` | Pixel data of the image being processed. † |
| `output_stride_in_bytes` | `stbir_int64` | Distance in bytes between adjacent image rows. † |

```c
STBIRDEF void stbir_set_buffer_ptrs ( STBIR_RESIZE * resize , const void * input_pixels , stbir_int64 input_stride_in_bytes , void * output_pixels , stbir_int64 output_stride_in_bytes )
```

**Native result:** `void`.

**Call shape [`stbir_set_buffer_ptrs`](../image.lm2#L76654):**

```lm2
image\stb\stbir_set_buffer_ptrs(input_resize input_input_pixels input_input_stride_in_bytes input_output_pixels input_output_stride_in_bytes)
```

**Implementation in header:** [stb_image_resize2.h:9777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9777) · [LMX adapter: image.lm2:76642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76642)

Source: [stb_image_resize2.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-700) · [LMX adapter: image.lm2:76642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76642)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a51dff097f65b289"></a>
## `stbir_set_datatypes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `input_type` | `stbir_datatype` | Numeric representation of source pixel components. † |
| `output_type` | `stbir_datatype` | Numeric representation of destination pixel components. † |

```c
STBIRDEF void stbir_set_datatypes ( STBIR_RESIZE * resize , stbir_datatype input_type , stbir_datatype output_type )
```

**Native result:** `void`.

**Call shape [`stbir_set_datatypes`](../image.lm2#L76797):**

```lm2
image\stb\stbir_set_datatypes(input_resize input_input_type input_output_type)
```

**Implementation in header:** [stb_image_resize2.h:9750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9750) · [LMX adapter: image.lm2:76790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76790)

Source: [stb_image_resize2.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-697) · [LMX adapter: image.lm2:76790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76790) · [stb_image_resize2.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-697) · [LMX adapter: image.lm2:76790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76790)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a507970306830b55"></a>
## `stbir_set_edgemodes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `horizontal_edge` | `stbir_edge` | Boundary-handling mode along the horizontal image axis. † |
| `vertical_edge` | `stbir_edge` | Boundary-handling mode along the vertical image axis. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_edgemodes ( STBIR_RESIZE * resize , stbir_edge horizontal_edge , stbir_edge vertical_edge )
```

**Native result:** `int`.

**Call shape [`stbir_set_edgemodes`](../image.lm2#L76810):**

```lm2
image\stb\stbir_set_edgemodes(input_resize input_horizontal_edge input_vertical_edge)
```

**Implementation in header:** [stb_image_resize2.h:9788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9788) · [LMX adapter: image.lm2:76802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76802)

Source: [stb_image_resize2.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-710) · [LMX adapter: image.lm2:76802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76802) · [stb_image_resize2.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-710) · [LMX adapter: image.lm2:76802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76802)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_807d4f994d675e39"></a>
## `stbir_set_filter_callbacks`

Old version of the filter callbacks (for backwards compatibility) - please use stbir_set_filter_callbacks_new for new code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `horizontal_filter` | `@stbir__kernel_callback` | Horizontal resampling filter or filter callback. † |
| `horizontal_support` | `@stbir__support_callback` | Callback defining the support of the horizontal filter. † |
| `vertical_filter` | `@stbir__kernel_callback` | Vertical resampling filter or filter callback. † |
| `vertical_support` | `@stbir__support_callback` | Callback defining the support of the vertical filter. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_filter_callbacks ( STBIR_RESIZE * resize , stbir__kernel_callback * horizontal_filter , stbir__support_callback * horizontal_support , stbir__kernel_callback * vertical_filter , stbir__support_callback * vertical_support )
```

**Native result:** `int`.

**Call shape [`stbir_set_filter_callbacks`](../image.lm2#L76772):**

```lm2
image\stb\stbir_set_filter_callbacks(input_resize input_horizontal_filter input_horizontal_support input_vertical_filter input_vertical_support)
```

**Implementation in header:** [stb_image_resize2.h:9824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9824) · [LMX adapter: image.lm2:76757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76757)

Source: [stb_image_resize2.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-734) · [LMX adapter: image.lm2:76757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76757) · [stb_image_resize2.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-735) · [LMX adapter: image.lm2:76757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76757) · [stb_image_resize2.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-735) · [LMX adapter: image.lm2:76757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76757)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_dcf819341bbba78a"></a>
## `stbir_set_filter_callbacks_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `horizontal_filter` | `@stbir__kernel_callback_new` | Horizontal resampling filter or filter callback. † |
| `horizontal_support` | `@stbir__support_callback_new` | Callback defining the support of the horizontal filter. † |
| `horizontal_radius` | `@stbir__radius_callback_new` | Horizontal filter support radius. † |
| `vertical_filter` | `@stbir__kernel_callback_new` | Vertical resampling filter or filter callback. † |
| `vertical_support` | `@stbir__support_callback_new` | Callback defining the support of the vertical filter. † |
| `vertical_radius` | `@stbir__radius_callback_new` | Vertical filter support radius. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_filter_callbacks_new ( STBIR_RESIZE * resize , stbir__kernel_callback_new * horizontal_filter , stbir__support_callback_new * horizontal_support , stbir__radius_callback_new * horizontal_radius , stbir__kernel_callback_new * vertical_filter , stbir__support_callback_new * vertical_support , stbir__radius_callback_new * vertical_radius )
```

**Native result:** `int`.

**Call shape [`stbir_set_filter_callbacks_new`](../image.lm2#L76752):**

```lm2
image\stb\stbir_set_filter_callbacks_new(input_resize input_horizontal_filter input_horizontal_support input_horizontal_radius input_vertical_filter input_vertical_support input_vertical_radius)
```

**Implementation in header:** [stb_image_resize2.h:9804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9804) · [LMX adapter: image.lm2:76735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76735)

Source: [stb_image_resize2.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-732) · [LMX adapter: image.lm2:76735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76735) · [stb_image_resize2.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-732) · [LMX adapter: image.lm2:76735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76735)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_d5f73500c85f6c54"></a>
## `stbir_set_filters`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `horizontal_filter` | `stbir_filter` | Horizontal resampling filter or filter callback. † |
| `vertical_filter` | `stbir_filter` | Vertical resampling filter or filter callback. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_filters ( STBIR_RESIZE * resize , stbir_filter horizontal_filter , stbir_filter vertical_filter )
```

**Native result:** `int`.

**Call shape [`stbir_set_filters`](../image.lm2#L76823):**

```lm2
image\stb\stbir_set_filters(input_resize input_horizontal_filter input_vertical_filter)
```

**Implementation in header:** [stb_image_resize2.h:9796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9796) · [LMX adapter: image.lm2:76815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76815)

Source: [stb_image_resize2.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-712) · [LMX adapter: image.lm2:76815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76815) · [stb_image_resize2.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-712) · [LMX adapter: image.lm2:76815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76815)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a8fd8a9c6520e220"></a>
## `stbir_set_input_subrect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `s0` | `stbir_real` | Normalized left boundary of the source image region. † |
| `t0` | `stbir_real` | Normalized top boundary of the source image region. † |
| `s1` | `stbir_real` | Normalized right boundary of the source image region. † |
| `t1` | `stbir_real` | Normalized bottom boundary of the source image region. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_input_subrect ( STBIR_RESIZE * resize , stbir_real s0 , stbir_real t0 , stbir_real s1 , stbir_real t1 )
```

**Native result:** `int`.

**Call shape [`stbir_set_input_subrect`](../image.lm2#L76851):**

```lm2
image\stb\stbir_set_input_subrect(input_resize input_s0 input_t0 input_s1 input_t1)
```

**Implementation in header:** [stb_image_resize2.h:9856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9856) · [LMX adapter: image.lm2:76841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76841)

Source: [stb_image_resize2.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-738) · [LMX adapter: image.lm2:76841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76841) · [stb_image_resize2.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-738) · [LMX adapter: image.lm2:76841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76841)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_763d5770bb2dd361"></a>
## `stbir_set_non_pm_alpha_speed_over_quality`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `non_pma_alpha_speed_over_quality` | `int` | Whether non-premultiplied alpha resampling favors speed over quality. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_non_pm_alpha_speed_over_quality ( STBIR_RESIZE * resize , int non_pma_alpha_speed_over_quality )
```

**Native result:** `int`.

**Call shape [`stbir_set_non_pm_alpha_speed_over_quality`](../image.lm2#L76666):**

```lm2
image\stb\stbir_set_non_pm_alpha_speed_over_quality(input_resize input_non_pma_alpha_speed_over_quality)
```

**Implementation in header:** [stb_image_resize2.h:9849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9849) · [LMX adapter: image.lm2:76659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76659)

Source: [stb_image_resize2.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-745) · [LMX adapter: image.lm2:76659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76659) · [stb_image_resize2.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-745) · [LMX adapter: image.lm2:76659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76659)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4aeb4be2ab780d7c"></a>
## `stbir_set_output_pixel_subrect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `subx` | `int` | Pixel subrectangle horizontal origin. † |
| `suby` | `int` | Pixel subrectangle vertical origin. † |
| `subw` | `int` | Pixel subrectangle width. † |
| `subh` | `int` | Pixel subrectangle height. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_output_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )
```

**Native result:** `int`.

**Call shape [`stbir_set_output_pixel_subrect`](../image.lm2#L76710):**

```lm2
image\stb\stbir_set_output_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
```

**Implementation in header:** [stb_image_resize2.h:9876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9876) · [LMX adapter: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76700)

Source: [stb_image_resize2.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-739) · [LMX adapter: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76700) · [stb_image_resize2.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-739) · [LMX adapter: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76700)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_9be0ea0f30ac903e"></a>
## `stbir_set_pixel_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `input_cb` | `@stbir_input_callback` | Callback supplying source pixel data. † |
| `output_cb` | `@stbir_output_callback` | Callback receiving resampled output pixel data. † |

```c
STBIRDEF void stbir_set_pixel_callbacks ( STBIR_RESIZE * resize , stbir_input_callback * input_cb , stbir_output_callback * output_cb )
```

**Native result:** `void`.

**Call shape [`stbir_set_pixel_callbacks`](../image.lm2#L76785):**

```lm2
image\stb\stbir_set_pixel_callbacks(input_resize input_input_cb input_output_cb)
```

**Implementation in header:** [stb_image_resize2.h:9758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9758) · [LMX adapter: image.lm2:76777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76777)

Source: [stb_image_resize2.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-698) · [LMX adapter: image.lm2:76777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76777) · [stb_image_resize2.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-698) · [LMX adapter: image.lm2:76777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76777)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_f73351b628826de0"></a>
## `stbir_set_pixel_layouts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `input_pixel_layout` | `stbir_pixel_layout` | Channel arrangement of the source pixels. † |
| `output_pixel_layout` | `stbir_pixel_layout` | Channel arrangement of the destination pixels. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_pixel_layouts ( STBIR_RESIZE * resize , stbir_pixel_layout input_pixel_layout , stbir_pixel_layout output_pixel_layout )
```

**Native result:** `int`.

**Call shape [`stbir_set_pixel_layouts`](../image.lm2#L76836):**

```lm2
image\stb\stbir_set_pixel_layouts(input_resize input_input_pixel_layout input_output_pixel_layout)
```

**Implementation in header:** [stb_image_resize2.h:9840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9840) · [LMX adapter: image.lm2:76828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76828)

Source: [stb_image_resize2.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-709) · [LMX adapter: image.lm2:76828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76828) · [stb_image_resize2.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-709) · [LMX adapter: image.lm2:76828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76828)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_99465efdbabc57e8"></a>
## `stbir_set_pixel_subrect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `subx` | `int` | Pixel subrectangle horizontal origin. † |
| `suby` | `int` | Pixel subrectangle vertical origin. † |
| `subw` | `int` | Pixel subrectangle width. † |
| `subh` | `int` | Pixel subrectangle height. † |

**LMX result type:** `int`.

```c
STBIRDEF int stbir_set_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )
```

**Native result:** `int`.

**Call shape [`stbir_set_pixel_subrect`](../image.lm2#L76719):**

```lm2
image\stb\stbir_set_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
```

**Implementation in header:** [stb_image_resize2.h:9891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9891) · [LMX adapter: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76700)

Source: [stb_image_resize2.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-737) · [LMX adapter: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76700) · [stb_image_resize2.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-737) · [LMX adapter: image.lm2:76700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76700)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_cd86b3d562392281"></a>
## `stbir_set_user_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resize` | `@STBIR_RESIZE` | Image-resizing operation descriptor and its settings. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
STBIRDEF void stbir_set_user_data ( STBIR_RESIZE * resize , void * user_data )
```

**Native result:** `void`.

**Call shape [`stbir_set_user_data`](../image.lm2#L76730):**

```lm2
image\stb\stbir_set_user_data(input_resize input_user_data)
```

**Implementation in header:** [stb_image_resize2.h:9770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-9770) · [LMX adapter: image.lm2:76724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76724)

Source: [stb_image_resize2.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=en#line-699) · [LMX adapter: image.lm2:76724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76724)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_75c40c0af4d9dd45"></a>
## `stbiw_convert_wchar_to_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | Destination UTF-8 byte buffer. † |
| `bufferlen` | `size_t` | Length or extent of the data referenced by `buffer`. † |
| `input` | `const: @wchar_t` | Input data consumed by the operation. † |

**LMX result type:** `int`.

```c
STBIWDEF int stbiw_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Native result:** `int`.

**Call shape [`stbiw_convert_wchar_to_utf8`](../image.lm2#L76912):**

```lm2
image\stb\stbiw_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
```

<a id="worked-capi_75c40c0af4d9dd45"></a>
**LMX example · `stbiw_convert_wchar_to_utf8`**

Compare the result of `stbiw_convert_wchar_to_utf8` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\stb\stbiw_convert_wchar_to_utf8(buffer bufferlen input)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [stb_image_write.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-338) · [LMX adapter: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

Source: [stb_image_write.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-210) · [LMX adapter: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896) · [stb_image_write.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=en#line-210) · [LMX adapter: image.lm2:76896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76896)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image compression](https://en.wikipedia.org/wiki/Image_compression) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_8ef482fd5e940770"></a>
## `stbrp_init_target`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@stbrp_context` | Rectangle-packing context used to place rectangles in a target area. † |
| `width` | `int` | Width of the rectangle-packing target. † |
| `height` | `int` | Height of the rectangle-packing target. † |
| `nodes` | `@stbrp_node` | Working nodes used by the rectangle packer. † |
| `num_nodes` | `int` | Number of entries in `nodes`. † |

```c
STBRP_DEF void stbrp_init_target ( stbrp_context * context , int width , int height , stbrp_node * nodes , int num_nodes )
```

**Native result:** `void`.

**Call shape [`stbrp_init_target`](../image.lm2#L77517):**

```lm2
image\stb\stbrp_init_target(input_context input_width input_height input_nodes input_num_nodes)
```

**Implementation in header — source variants:** [stb_rect_pack.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-262) · [LMX adapter: image.lm2:77506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77506) · [stb_truetype.h:4032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4032) · [LMX adapter: image.lm2:77506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77506)

Source: [stb_rect_pack.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-131) · [LMX adapter: image.lm2:77506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77506) · [stb_rect_pack.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-131) · [LMX adapter: image.lm2:77506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77506)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_7089a08a9068cff7"></a>
## `stbrp_pack_rects`

Mostly for internal use, but this is the maximum supported coordinate value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@stbrp_context` | Rectangle-packing context used to place rectangles in a target area. † |
| `rects` | `@stbrp_rect` | Array of rectangles to place in the packing target. † |
| `num_rects` | `int` | Number of entries in `rects`. † |

**LMX result type:** `int`.

```c
STBRP_DEF int stbrp_pack_rects ( stbrp_context * context , stbrp_rect * rects , int num_rects )
```

**Native result:** `int`.

**Call shape [`stbrp_pack_rects`](../image.lm2#L77532):**

```lm2
image\stb\stbrp_pack_rects(input_context input_rects input_num_rects)
```

**Implementation in header — source variants:** [stb_rect_pack.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-547) · [LMX adapter: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77522) · [stb_truetype.h:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4043) · [LMX adapter: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77522)

Source: [stb_rect_pack.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-89) · [LMX adapter: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77522) · [stb_rect_pack.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-91) · [LMX adapter: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77522) · [stb_rect_pack.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-91) · [LMX adapter: image.lm2:77522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77522)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="scenario-stb-pack-atlas"></a>
**Pack rectangles into a texture atlas**

Pack two 4-by-4 squares and two 8-by-2 rectangles into an 8-by-8 atlas, providing eight scratch nodes to the packer.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/image.lm2"

StbPackAtlas:
    return: int
    run:
        image\stb\stbrp_context: context
        [8]image\stb\stbrp_node: nodes
        [4]image\stb\stbrp_rect: items
        int: i := 0
        while: i < 4
            items[i]\id := i
            items[i]\w := 4
            items[i]\h := 4
            if: i >= 2
                items[i]\w := 8
                items[i]\h := 2
            i += 1
        image\stbrp_init_target(@context 8 8 @nodes[0] 8)
        if: image\stbrp_pack_rects(@context @items[0] 4) != 1
            return: 1
        i := 0
        while: i < 4
            if: items[i]\was_packed = 0 || items[i]\x + items[i]\w > 8 || items[i]\y + items[i]\h > 8
                return: 1
            int: j := 0
            while: j < i
                int: separate := items[i]\x + items[i]\w <= items[j]\x || items[j]\x + items[j]\w <= items[i]\x || items[i]\y + items[i]\h <= items[j]\y || items[j]\y + items[j]\h <= items[i]\y
                if: separate = 0
                    return: 1
                j += 1
            i += 1
        Standard\puts("stb-pack-atlas: ok")
        return: 0
```

All four items receive coordinates within the atlas. Pairwise checks confirm that their occupied areas do not overlap.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=en&ref=main#line-1)


<a id="method-capi_cc91fb9034ef88a5"></a>
## `stbrp_setup_allow_out_of_mem`

Initialize a rectangle packer to: pack a rectangle that is 'width' by 'height' in dimensions using temporary storage provided by the array 'nodes', which is 'num_nodes' long

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@stbrp_context` | Rectangle-packing context used to place rectangles in a target area. † |
| `allow_out_of_mem` | `int` | Whether packing may fail for insufficient working nodes instead of quantizing widths. † |

```c
STBRP_DEF void stbrp_setup_allow_out_of_mem ( stbrp_context * context , int allow_out_of_mem )
```

**Native result:** `void`.

**Call shape [`stbrp_setup_allow_out_of_mem`](../image.lm2#L77489):**

```lm2
image\stb\stbrp_setup_allow_out_of_mem(input_context input_allow_out_of_mem)
```

<details>
<summary>Details from the library documentation</summary>

You must call this function every time you start packing into a new target.

There is no "shutdown" function. The 'nodes' memory must stay valid for
the following stbrp_pack_rects() call (or calls), but can be freed after
the call (or calls) finish.

Note: to guarantee best results, either:
1. make sure 'num_nodes' >= 'width'
or  2. call stbrp_allow_out_of_mem() defined below with 'allow_out_of_mem = 1'

If you don't do either of the above things, widths will be quantized to multiples
of small integers to guarantee the algorithm doesn't run out of temporary storage.

If you do #2, then the non-quantized algorithm will be used, but the algorithm
may run out of temporary storage and be unable to pack some rectangles.

</details>

**Implementation in header:** [stb_rect_pack.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-242) · [LMX adapter: image.lm2:77481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77481)

Source: [stb_rect_pack.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-132) · [LMX adapter: image.lm2:77481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77481) · [stb_rect_pack.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-152) · [LMX adapter: image.lm2:77481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77481) · [stb_rect_pack.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-152) · [LMX adapter: image.lm2:77481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77481)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_00aefcbf38860088"></a>
## `stbrp_setup_heuristic`

Optionally call this function after init but before doing any packing to change the handling of the out-of-temp-memory scenario, described above. If you call init again, this will be reset to the default (false).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@stbrp_context` | Rectangle-packing context used to place rectangles in a target area. † |
| `heuristic` | `int` | Rectangle-packing heuristic to use. † |

```c
STBRP_DEF void stbrp_setup_heuristic ( stbrp_context * context , int heuristic )
```

**Native result:** `void`.

**Call shape [`stbrp_setup_heuristic`](../image.lm2#L77501):**

```lm2
image\stb\stbrp_setup_heuristic(input_context input_heuristic)
```

<a id="worked-capi_00aefcbf38860088"></a>
**LMX example · `stbrp_setup_heuristic`**

Call `stbrp_setup_heuristic` only after a settings change.

```lm2
if: settingsChanged
    image\stb\stbrp_setup_heuristic(context heuristic)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**Implementation in header:** [stb_rect_pack.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-230) · [LMX adapter: image.lm2:77493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77493)

Source: [stb_rect_pack.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-153) · [LMX adapter: image.lm2:77493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77493) · [stb_rect_pack.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-158) · [LMX adapter: image.lm2:77493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77493) · [stb_rect_pack.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=en#line-158) · [LMX adapter: image.lm2:77493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77493)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_c2548970fa8dcf88"></a>
## `stbsp_set_separators`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `comma` | `char` | Character used as the digit-grouping separator. † |
| `period` | `char` | Character used as the decimal separator. † |

```c
extern void stbsp_set_separators ( char comma , char period )
```

**Native result:** `void`.

**Call shape [`stbsp_set_separators`](../text.lm2#L9516):**

```lm2
text\stb\stbsp_set_separators(input_comma input_period)
```

**Implementation in header:** [stb_sprintf.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-274) · [LMX adapter: text.lm2:9511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9511)

Source: [stb_sprintf.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-214) · [LMX adapter: text.lm2:9511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9511) · [stb_sprintf.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-274) · [LMX adapter: text.lm2:9511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9511)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_756a3c9aeecce38b"></a>
## `stbsp_snprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination or staging buffer receiving formatted text. † |
| `count` | `int` | Maximum output-buffer size for the bounded formatting call. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
extern int stbsp_snprintf ( char * buf , int count , char const * fmt , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

**Native result:** `int`.

**Call form `stbsp_snprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [stb_sprintf.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1460) · [LMX description: base_stb.lmx:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=en#line-1500)

Source: [stb_sprintf.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-211) · [LMX description: base_stb.lmx:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=en#line-1500) · [stb_sprintf.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1460) · [LMX description: base_stb.lmx:1500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=en#line-1500)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_92920780d2264111"></a>
## `stbsp_sprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination or staging buffer receiving formatted text. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
extern int stbsp_sprintf ( char * buf , char const * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Native result:** `int`.

**Call form `stbsp_sprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [stb_sprintf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1376) · [LMX description: base_stb.lmx:1501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=en#line-1501)

Source: [stb_sprintf.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-210) · [LMX description: base_stb.lmx:1501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=en#line-1501) · [stb_sprintf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1376) · [LMX description: base_stb.lmx:1501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=en#line-1501)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4f546e3a07ae66df"></a>
## `stbsp_vsnprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination or staging buffer receiving formatted text. † |
| `count` | `int` | Maximum output-buffer size for the bounded formatting call. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
extern int stbsp_vsnprintf ( char * buf , int count , char const * fmt , va_list va )
```

**Native result:** `int`.

**Call shape [`stbsp_vsnprintf`](../text.lm2#L9564):**

```lm2
text\stb\stbsp_vsnprintf(input_buf input_count input_fmt input_va)
```

**Implementation in header:** [stb_sprintf.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1430) · [LMX adapter: text.lm2:9553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9553)

Source: [stb_sprintf.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-209) · [LMX adapter: text.lm2:9553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9553) · [stb_sprintf.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1430) · [LMX adapter: text.lm2:9553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9553)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_559c22560b0d2966"></a>
## `stbsp_vsprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination or staging buffer receiving formatted text. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
extern int stbsp_vsprintf ( char * buf , char const * fmt , va_list va )
```

**Native result:** `int`.

**Call shape [`stbsp_vsprintf`](../text.lm2#L9548):**

```lm2
text\stb\stbsp_vsprintf(input_buf input_fmt input_va)
```

**Implementation in header:** [stb_sprintf.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1472) · [LMX adapter: text.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9539)

Source: [stb_sprintf.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-208) · [LMX adapter: text.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9539) · [stb_sprintf.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1472) · [LMX adapter: text.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9539)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_c77a61bc6bff860e"></a>
## `stbsp_vsprintfcb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `callback` | `@STBSP_SPRINTFCB` | Callback consuming completed chunks of formatted text. † |
| `user` | `@` | User context passed to the formatted-output callback. † |
| `buf` | `@char` | Destination or staging buffer receiving formatted text. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
extern int stbsp_vsprintfcb ( STBSP_SPRINTFCB * callback , void * user , char * buf , char const * fmt , va_list va )
```

**Native result:** `int`.

**Call shape [`stbsp_vsprintfcb`](../text.lm2#L9534):**

```lm2
text\stb\stbsp_vsprintfcb(input_callback input_user input_buf input_fmt input_va)
```

**Implementation in header:** [stb_sprintf.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-349) · [LMX adapter: text.lm2:9521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9521)

Source: [stb_sprintf.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-213) · [LMX adapter: text.lm2:9521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9521) · [stb_sprintf.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-349) · [LMX adapter: text.lm2:9521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9521)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_715d3351c35f2904"></a>
## `stbte_action`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `act` | `enum_stbte_action` | Editor action identifier to execute. † |

```c
extern void stbte_action ( stbte_tilemap * tm , enum stbte_action act )
```

**Native result:** `void`.

**Call shape [`stbte_action`](../image.lm2#L77561):**

```lm2
image\stb\stbte_action(input_tm input_act)
```

**Implementation in header:** [stb_tilemap_editor.h:4083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4083) · [LMX adapter: image.lm2:77555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77555)

Source: [stb_tilemap_editor.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-438) · [LMX adapter: image.lm2:77555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77555) · [stb_tilemap_editor.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-438) · [LMX adapter: image.lm2:77555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77555)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_dabac9fe3dccbdce"></a>
## `stbte_clear_map`

set the dimensions of the level, overrides previous stbte_create_map() values or anything the user has changed

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |

```c
extern void stbte_clear_map ( stbte_tilemap * tm )
```

**Native result:** `void`.

**Call shape [`stbte_clear_map`](../image.lm2#L78212):**

```lm2
image\stb\stbte_clear_map(input_tm)
```

**Implementation in header:** [stb_tilemap_editor.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1213) · [LMX adapter: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78207)

Source: [stb_tilemap_editor.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-467) · [LMX adapter: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78207) · [stb_tilemap_editor.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-470) · [LMX adapter: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78207)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_511292a4e83e5d18"></a>
## `stbte_create_map`

/////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `map_x` | `int` | Initial map width in tile cells. † |
| `map_y` | `int` | Initial map height in tile cells. † |
| `map_layers` | `int` | Number of tile-map layers. † |
| `spacing_x` | `int` | Tile spacing on the x axis. † |
| `spacing_y` | `int` | Tile spacing on the y axis. † |
| `max_tiles` | `int` | Maximum number of tile definitions supported by the editor. † |

**LMX result type:** `@stbte_tilemap`.

```c
extern stbte_tilemap * stbte_create_map ( int map_x , int map_y , int map_layers , int spacing_x , int spacing_y , int max_tiles )
```

**Native result:** `stbte_tilemap *`.

**Call shape [`stbte_create_map`](../image.lm2#L76016):**

```lm2
image\stb\stbte_create_map(input_map_x input_map_y input_map_layers input_spacing_x input_spacing_y input_max_tiles)
```

<details>
<summary>Details from the library documentation</summary>

creation

</details>

**Implementation in header:** [stb_tilemap_editor.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1007) · [LMX adapter: image.lm2:76005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76005)

Source: [stb_tilemap_editor.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-362) · [LMX adapter: image.lm2:76005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76005) · [stb_tilemap_editor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-367) · [LMX adapter: image.lm2:76005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76005) · [stb_tilemap_editor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-367) · [LMX adapter: image.lm2:76005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76005)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4fb3a4259d2c5406"></a>
## `stbte_define_tile`

create an editable tilemap map_x : dimensions of map horizontally (user can change this in editor), <= STBTE_MAX_TILEMAP_X map_y : dimensions of map vertically (user can change this in editor) <= STBTE_MAX_TILEMAP_Y map_layers : number of layers to use (fixed), <= STBTE_MAX_LAYERS spacing_x : initial horizontal distance between left edges of map tiles in stb_tilemap_editor pixels spacing_y : initial vertical distance between top edges of map tiles in stb_tilemap_editor pixels max_tiles : maximum number of tiles that can defined

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `id` | `ushort` | Tile identifier registered or selected by the operation. † |
| `layermask` | `uint` | Bit mask of map layers on which the tile is permitted. † |
| `category` | `const: @char` | Palette category assigned to the tile. † |

```c
extern void stbte_define_tile ( stbte_tilemap * tm , unsigned short id , unsigned int layermask , const char * category )
```

**Native result:** `void`.

**Call shape [`stbte_define_tile`](../image.lm2#L77794):**

```lm2
image\stb\stbte_define_tile(input_tm input_id input_layermask input_category)
```

<details>
<summary>Details from the library documentation</summary>

If insufficient memory, returns NULL

</details>

**Implementation in header:** [stb_tilemap_editor.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1102) · [LMX adapter: image.lm2:77780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77780)

Source: [stb_tilemap_editor.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-368) · [LMX adapter: image.lm2:77780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77780) · [stb_tilemap_editor.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-378) · [LMX adapter: image.lm2:77780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77780) · [stb_tilemap_editor.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-378) · [LMX adapter: image.lm2:77780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77780)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_806236b1268dae8d"></a>
## `stbte_draw`

call this once to set the size; if you resize, call it again

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |

```c
extern void stbte_draw ( stbte_tilemap * tm )
```

**Native result:** `void`.

**Call shape [`stbte_draw`](../image.lm2#L78218):**

```lm2
image\stb\stbte_draw(input_tm)
```

<details>
<summary>Details from the library documentation</summary>

//////

every frame

</details>

**Implementation in header:** [stb_tilemap_editor.h:4053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4053) · [LMX adapter: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78207)

Source: [stb_tilemap_editor.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-388) · [LMX adapter: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78207) · [stb_tilemap_editor.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-396) · [LMX adapter: image.lm2:78207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78207)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a7605ed409c7cf0d"></a>
## `stbte_get_dimensions`

/////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `max_x` | `@int` | Result location for the tile-map extent on the x axis. † |
| `max_y` | `@int` | Result location for the tile-map extent on the y axis. † |

```c
extern void stbte_get_dimensions ( stbte_tilemap * tm , int * max_x , int * max_y )
```

**Native result:** `void`.

**Call shape [`stbte_get_dimensions`](../image.lm2#L77763):**

```lm2
image\stb\stbte_get_dimensions(input_tm input_max_x input_max_y)
```

<details>
<summary>Details from the library documentation</summary>

save/load

There is no editor file format. You have to save and load the data yourself
through the following functions. You can also use these functions to get the
data to generate game-formatted levels directly. (But make sure you save
first! You may also want to autosave to a temp file periodically, etc etc.)

</details>

**Implementation in header:** [stb_tilemap_editor.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1135) · [LMX adapter: image.lm2:77755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77755)

Source: [stb_tilemap_editor.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-440) · [LMX adapter: image.lm2:77755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77755) · [stb_tilemap_editor.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-451) · [LMX adapter: image.lm2:77755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77755) · [stb_tilemap_editor.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-451) · [LMX adapter: image.lm2:77755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77755)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_af3317934b98a7f6"></a>
## `stbte_get_link`

get the property array associated with the tile at x,y. this is an array of floats that is STBTE_MAX_PROPERTIES in length; you have to interpret the slots according to the semantics you've chosen

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Tile-map cell coordinate on the x axis. † |
| `y` | `int` | Tile-map cell coordinate on the y axis. † |
| `destx` | `@int` | Result location for the linked-cell x coordinate. † |
| `desty` | `@int` | Result location for the linked-cell y coordinate. † |

```c
extern void stbte_get_link ( stbte_tilemap * tm , int x , int y , int * destx , int * desty )
```

**Native result:** `void`.

**Call shape [`stbte_get_link`](../image.lm2#L77750):**

```lm2
image\stb\stbte_get_link(input_tm input_x input_y input_destx input_desty)
```

**Implementation in header:** [stb_tilemap_editor.h:1157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1157) · [LMX adapter: image.lm2:77738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77738)

Source: [stb_tilemap_editor.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-459) · [LMX adapter: image.lm2:77738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77738) · [stb_tilemap_editor.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-463) · [LMX adapter: image.lm2:77738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77738) · [stb_tilemap_editor.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-463) · [LMX adapter: image.lm2:77738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77738)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4a0d48d8520c0ff9"></a>
## `stbte_get_properties`

returns an array of shorts that is 'map_layers' in length. each short is either one of the tile_id values from define_tile, or STBTE_EMPTY.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Tile-map cell coordinate on the x axis. † |
| `y` | `int` | Tile-map cell coordinate on the y axis. † |

**LMX result type:** `@float`.

```c
extern float * stbte_get_properties ( stbte_tilemap * tm , int x , int y )
```

**Native result:** `float *`.

**Call shape [`stbte_get_properties`](../image.lm2#L77615):**

```lm2
image\stb\stbte_get_properties(input_tm input_x input_y)
```

**Implementation in header:** [stb_tilemap_editor.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1149) · [LMX adapter: image.lm2:77605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77605)

Source: [stb_tilemap_editor.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-455) · [LMX adapter: image.lm2:77605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77605) · [stb_tilemap_editor.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-458) · [LMX adapter: image.lm2:77605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77605) · [stb_tilemap_editor.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-458) · [LMX adapter: image.lm2:77605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77605)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_2c4cadb7c10b5f9c"></a>
## `stbte_get_tile`

get the dimensions of the level, since the user can change them

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Tile-map cell coordinate on the x axis. † |
| `y` | `int` | Tile-map cell coordinate on the y axis. † |

**LMX result type:** `@short`.

```c
extern short * stbte_get_tile ( stbte_tilemap * tm , int x , int y )
```

**Native result:** `short *`.

**Call shape [`stbte_get_tile`](../image.lm2#L77628):**

```lm2
image\stb\stbte_get_tile(input_tm input_x input_y)
```

**Implementation in header:** [stb_tilemap_editor.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1141) · [LMX adapter: image.lm2:77619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77619)

Source: [stb_tilemap_editor.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-452) · [LMX adapter: image.lm2:77619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77619) · [stb_tilemap_editor.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-454) · [LMX adapter: image.lm2:77619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77619) · [stb_tilemap_editor.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-454) · [LMX adapter: image.lm2:77619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77619)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_5fc3b37f804d5b6f"></a>
## `stbte_mouse_button`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Mouse position on the x axis in editor coordinates. † |
| `y` | `int` | Mouse position on the y axis in editor coordinates. † |
| `right` | `int` | Whether the mouse-button event refers to the right button. † |
| `down` | `int` | Whether the mouse button is being pressed. † |
| `shifted` | `int` | Whether the Shift modifier is active for the editor input. † |
| `scrollkey` | `int` | Whether the editor scroll modifier is active. † |

```c
extern void stbte_mouse_button ( stbte_tilemap * tm , int x , int y , int right , int down , int shifted , int scrollkey )
```

**Native result:** `void`.

**Call shape [`stbte_mouse_button`](../image.lm2#L77716):**

```lm2
image\stb\stbte_mouse_button(input_tm input_x input_y input_right input_down input_shifted input_scrollkey)
```

**Implementation in header:** [stb_tilemap_editor.h:4067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4067) · [LMX adapter: image.lm2:77705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77705)

Source: [stb_tilemap_editor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-411) · [LMX adapter: image.lm2:77705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77705) · [stb_tilemap_editor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-411) · [LMX adapter: image.lm2:77705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77705)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4d8c6aeb7b46cccf"></a>
## `stbte_mouse_move`

otherwise, hook these up explicitly:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Mouse position on the x axis in editor coordinates. † |
| `y` | `int` | Mouse position on the y axis in editor coordinates. † |
| `shifted` | `int` | Whether the Shift modifier is active for the editor input. † |
| `scrollkey` | `int` | Whether the editor scroll modifier is active. † |

```c
extern void stbte_mouse_move ( stbte_tilemap * tm , int x , int y , int shifted , int scrollkey )
```

**Native result:** `void`.

**Call shape [`stbte_mouse_move`](../image.lm2#L77700):**

```lm2
image\stb\stbte_mouse_move(input_tm input_x input_y input_shifted input_scrollkey)
```

**Implementation in header:** [stb_tilemap_editor.h:4059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4059) · [LMX adapter: image.lm2:77690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77690)

Source: [stb_tilemap_editor.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-409) · [LMX adapter: image.lm2:77690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77690) · [stb_tilemap_editor.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-410) · [LMX adapter: image.lm2:77690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77690) · [stb_tilemap_editor.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-410) · [LMX adapter: image.lm2:77690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77690)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_f6f9ee0790aaa186"></a>
## `stbte_mouse_sdl`

/////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `sdl_event` | `const: @` | SDL input event translated into editor input. † |
| `xscale` | `float` | Scale applied to SDL mouse x coordinates. † |
| `yscale` | `float` | Scale applied to SDL mouse y coordinates. † |
| `xoffset` | `int` | Offset applied to translated mouse x coordinates. † |
| `yoffset` | `int` | Offset applied to translated mouse y coordinates. † |

```c
extern void stbte_mouse_sdl ( stbte_tilemap * tm , const void * sdl_event , float xscale , float yscale , int xoffset , int yoffset )
```

**Native result:** `void`.

**Call shape [`stbte_mouse_sdl`](../image.lm2#L77550):**

```lm2
image\stb\stbte_mouse_sdl(input_tm input_sdl_event input_xscale input_yscale input_xoffset input_yoffset)
```

<details>
<summary>Details from the library documentation</summary>

user input

if you're using SDL, call the next function for SDL_MOUSEMOTION, SDL_MOUSEBUTTONDOWN, SDL_MOUSEBUTTONUP, SDL_MOUSEWHEEL;
the transformation lets you scale from SDL mouse coords to stb_tilemap_editor coords

</details>

**Implementation in header:** [stb_tilemap_editor.h:4114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4114) · [LMX adapter: image.lm2:77537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77537)

Source: [stb_tilemap_editor.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-400) · [LMX adapter: image.lm2:77537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77537) · [stb_tilemap_editor.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-407) · [LMX adapter: image.lm2:77537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77537) · [stb_tilemap_editor.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-407) · [LMX adapter: image.lm2:77537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77537)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_6d06964fb6fff5d4"></a>
## `stbte_mouse_wheel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Mouse position on the x axis in editor coordinates. † |
| `y` | `int` | Mouse position on the y axis in editor coordinates. † |
| `vscroll` | `int` | Vertical mouse-wheel scroll amount. † |

```c
extern void stbte_mouse_wheel ( stbte_tilemap * tm , int x , int y , int vscroll )
```

**Native result:** `void`.

**Call shape [`stbte_mouse_wheel`](../image.lm2#L77641):**

```lm2
image\stb\stbte_mouse_wheel(input_tm input_x input_y input_vscroll)
```

**Implementation in header:** [stb_tilemap_editor.h:4078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4078) · [LMX adapter: image.lm2:77633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77633)

Source: [stb_tilemap_editor.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-412) · [LMX adapter: image.lm2:77633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77633) · [stb_tilemap_editor.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-412) · [LMX adapter: image.lm2:77633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77633)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_9588c99fd0c14ae8"></a>
## `stbte_set_background_tile`

set a link going from x,y to destx,desty. to force no link, use destx=desty=-1

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `id` | `short` | Tile identifier registered or selected by the operation. † |

```c
extern void stbte_set_background_tile ( stbte_tilemap * tm , short id )
```

**Native result:** `void`.

**Call shape [`stbte_set_background_tile`](../image.lm2#L77775):**

```lm2
image\stb\stbte_set_background_tile(input_tm input_id)
```

<details>
<summary>Details from the library documentation</summary>

/////

optional

</details>

**Implementation in header:** [stb_tilemap_editor.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1067) · [LMX adapter: image.lm2:77768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77768)

Source: [stb_tilemap_editor.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-481) · [LMX adapter: image.lm2:77768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77768) · [stb_tilemap_editor.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-489) · [LMX adapter: image.lm2:77768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77768) · [stb_tilemap_editor.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-489) · [LMX adapter: image.lm2:77768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77768)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_ec07c5eec417aa7c"></a>
## `stbte_set_dimensions`

returns an array of map_layers shorts. each short is either one of the tile_id values from define_tile, or STBTE_EMPTY

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `max_x` | `int` | New tile-map extent on the x axis. † |
| `max_y` | `int` | New tile-map extent on the y axis. † |

```c
extern void stbte_set_dimensions ( stbte_tilemap * tm , int max_x , int max_y )
```

**Native result:** `void`.

**Call shape [`stbte_set_dimensions`](../image.lm2#L77601):**

```lm2
image\stb\stbte_set_dimensions(input_tm input_max_x input_max_y)
```

**Implementation in header:** [stb_tilemap_editor.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1203) · [LMX adapter: image.lm2:77592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77592)

Source: [stb_tilemap_editor.h:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1200) · [LMX adapter: image.lm2:77592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77592) · [stb_tilemap_editor.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-466) · [LMX adapter: image.lm2:77592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77592) · [stb_tilemap_editor.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-466) · [LMX adapter: image.lm2:77592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77592)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4df59943f9f126f7"></a>
## `stbte_set_display`

call this repeatedly for each tile to install the tile definitions into the editable tilemap tm : tilemap created by stbte_create_map id : unique identifier for each tile, 0 <= id < 32768 layermask : bitmask of which layers tile is allowed on: 1 = layer 0, 255 = layers 0..7 (note that onscreen, the editor numbers the layers from 1 not 0) layer 0 is the furthest back, layer 1 is just in front of layer 0, etc category : which category this tile is grouped in

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x0` | `int` | Minimum x coordinate of the editor display rectangle. † |
| `y0` | `int` | Minimum y coordinate of the editor display rectangle. † |
| `x1` | `int` | Maximum x coordinate of the editor display rectangle. † |
| `y1` | `int` | Maximum y coordinate of the editor display rectangle. † |

```c
extern void stbte_set_display ( int x0 , int y0 , int x1 , int y1 )
```

**Native result:** `void`.

**Call shape [`stbte_set_display`](../image.lm2#L76080):**

```lm2
image\stb\stbte_set_display(input_x0 input_y0 input_x1 input_y1)
```

**Implementation in header:** [stb_tilemap_editor.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1094) · [LMX adapter: image.lm2:76069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76069)

Source: [stb_tilemap_editor.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-379) · [LMX adapter: image.lm2:76069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76069) · [stb_tilemap_editor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-387) · [LMX adapter: image.lm2:76069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76069) · [stb_tilemap_editor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-387) · [LMX adapter: image.lm2:76069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76069)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_d7c89bc5cab91b33"></a>
## `stbte_set_layername`

call this to set the spacing of map tiles and the spacing of palette tiles. if you rescale your display, call it again (e.g. you can implement map zooming yourself)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `layer` | `int` | Tile-map layer selected by the operation. † |
| `layername` | `const: @char` | Display name assigned to the tile-map layer. † |

```c
extern void stbte_set_layername ( stbte_tilemap * tm , int layer , const char * layername )
```

**Native result:** `void`.

**Call shape [`stbte_set_layername`](../image.lm2#L77587):**

```lm2
image\stb\stbte_set_layername(input_tm input_layer input_layername)
```

**Implementation in header:** [stb_tilemap_editor.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1123) · [LMX adapter: image.lm2:77577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77577)

Source: [stb_tilemap_editor.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-498) · [LMX adapter: image.lm2:77577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77577) · [stb_tilemap_editor.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-501) · [LMX adapter: image.lm2:77577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77577) · [stb_tilemap_editor.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-501) · [LMX adapter: image.lm2:77577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77577)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1191b307ec9adde5"></a>
## `stbte_set_link`

set the value of the n'th slot of the tile at x,y

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Tile-map cell coordinate on the x axis. † |
| `y` | `int` | Tile-map cell coordinate on the y axis. † |
| `destx` | `int` | Destination linked-cell coordinate on the x axis. † |
| `desty` | `int` | Destination linked-cell coordinate on the y axis. † |

```c
extern void stbte_set_link ( stbte_tilemap * tm , int x , int y , int destx , int desty )
```

**Native result:** `void`.

**Call shape [`stbte_set_link`](../image.lm2#L77686):**

```lm2
image\stb\stbte_set_link(input_tm input_x input_y input_destx input_desty)
```

**Implementation in header:** [stb_tilemap_editor.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1190) · [LMX adapter: image.lm2:77676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77676)

Source: [stb_tilemap_editor.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-478) · [LMX adapter: image.lm2:77676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77676) · [stb_tilemap_editor.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-480) · [LMX adapter: image.lm2:77676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77676) · [stb_tilemap_editor.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-480) · [LMX adapter: image.lm2:77676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77676)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_e09398c2769cea36"></a>
## `stbte_set_property`

tile is your tile_id from define_tile, or STBTE_EMPTY

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Tile-map cell coordinate on the x axis. † |
| `y` | `int` | Tile-map cell coordinate on the y axis. † |
| `n` | `int` | Index of the tile property to update. † |
| `val` | `float` | New value of the selected tile property. † |

```c
extern void stbte_set_property ( stbte_tilemap * tm , int x , int y , int n , float val )
```

**Native result:** `void`.

**Call shape [`stbte_set_property`](../image.lm2#L77657):**

```lm2
image\stb\stbte_set_property(input_tm input_x input_y input_n input_val)
```

**Implementation in header:** [stb_tilemap_editor.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1174) · [LMX adapter: image.lm2:77646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77646)

Source: [stb_tilemap_editor.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-475) · [LMX adapter: image.lm2:77646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77646) · [stb_tilemap_editor.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-477) · [LMX adapter: image.lm2:77646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77646) · [stb_tilemap_editor.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-477) · [LMX adapter: image.lm2:77646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77646)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_eeac7db476c9d225"></a>
## `stbte_set_sidewidths`

selects the tile to fill the bottom layer with and used to clear bottom tiles to; should be same ID as

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `left` | `int` | Width of the left editor sidebar. † |
| `right` | `int` | Whether the mouse-button event refers to the right button. † |

```c
extern void stbte_set_sidewidths ( int left , int right )
```

**Native result:** `void`.

**Call shape [`stbte_set_sidewidths`](../image.lm2#L76001):**

```lm2
image\stb\stbte_set_sidewidths(input_left input_right)
```

<a id="worked-capi_eeac7db476c9d225"></a>
**LMX example · `stbte_set_sidewidths`**

Call `stbte_set_sidewidths` only after a settings change.

```lm2
if: settingsChanged
    image\stb\stbte_set_sidewidths(left right)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**Implementation in header:** [stb_tilemap_editor.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1088) · [LMX adapter: image.lm2:75995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75995)

Source: [stb_tilemap_editor.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-490) · [LMX adapter: image.lm2:75995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75995) · [stb_tilemap_editor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-493) · [LMX adapter: image.lm2:75995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75995) · [stb_tilemap_editor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-493) · [LMX adapter: image.lm2:75995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-75995)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_05f69fb1070ac321"></a>
## `stbte_set_spacing`

call this once to set the left & right side widths. don't call it again since the user can change it

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `spacing_x` | `int` | Tile spacing on the x axis. † |
| `spacing_y` | `int` | Tile spacing on the y axis. † |
| `palette_spacing_x` | `int` | Palette tile spacing on the x axis. † |
| `palette_spacing_y` | `int` | Palette tile spacing on the y axis. † |

```c
extern void stbte_set_spacing ( stbte_tilemap * tm , int spacing_x , int spacing_y , int palette_spacing_x , int palette_spacing_y )
```

**Native result:** `void`.

**Call shape [`stbte_set_spacing`](../image.lm2#L77672):**

```lm2
image\stb\stbte_set_spacing(input_tm input_spacing_x input_spacing_y input_palette_spacing_x input_palette_spacing_y)
```

**Implementation in header:** [stb_tilemap_editor.h:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1080) · [LMX adapter: image.lm2:77662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77662)

Source: [stb_tilemap_editor.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-494) · [LMX adapter: image.lm2:77662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77662) · [stb_tilemap_editor.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-497) · [LMX adapter: image.lm2:77662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77662) · [stb_tilemap_editor.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-497) · [LMX adapter: image.lm2:77662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77662)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_8b7857ec52df51c1"></a>
## `stbte_set_tile`

clears the map, including the region outside the defined region, so if the user expands the map, they won't see garbage there

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `x` | `int` | Tile-map cell coordinate on the x axis. † |
| `y` | `int` | Tile-map cell coordinate on the y axis. † |
| `layer` | `int` | Tile-map layer selected by the operation. † |
| `tile` | `short` | Tile identifier written into the selected map cell. † |

```c
extern void stbte_set_tile ( stbte_tilemap * tm , int x , int y , int layer , signed short tile )
```

**Native result:** `void`.

**Call shape [`stbte_set_tile`](../image.lm2#L77733):**

```lm2
image\stb\stbte_set_tile(input_tm input_x input_y input_layer input_tile)
```

**Implementation in header:** [stb_tilemap_editor.h:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-1230) · [LMX adapter: image.lm2:77721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77721)

Source: [stb_tilemap_editor.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-471) · [LMX adapter: image.lm2:77721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77721) · [stb_tilemap_editor.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-474) · [LMX adapter: image.lm2:77721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77721) · [stb_tilemap_editor.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-474) · [LMX adapter: image.lm2:77721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77721)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_a6f92922be9c6daf"></a>
## `stbte_tick`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@stbte_tilemap` | Tile-map editor state containing the editable tile grid and UI state. † |
| `time_in_seconds_since_last_frame` | `float` | Time elapsed since the previous editor frame, in seconds. † |

```c
extern void stbte_tick ( stbte_tilemap * tm , float time_in_seconds_since_last_frame )
```

**Native result:** `void`.

**Call shape [`stbte_tick`](../image.lm2#L77572):**

```lm2
image\stb\stbte_tick(input_tm input_time_in_seconds_since_last_frame)
```

**Implementation in header:** [stb_tilemap_editor.h:4106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-4106) · [LMX adapter: image.lm2:77566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77566)

Source: [stb_tilemap_editor.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-398) · [LMX adapter: image.lm2:77566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77566) · [stb_tilemap_editor.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=en#line-398) · [LMX adapter: image.lm2:77566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77566)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_31c1b15144c8f4fd"></a>
## `stbtt_BakeFontBitmap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uchar` | Bytes of the TrueType/OpenType font or font collection. † |
| `offset` | `int` | font location (use offset=0 for plain .ttf) |
| `pixel_height` | `float` | height of font in pixels |
| `pixels` | `@uchar` | Destination grayscale bitmap used for the font atlas. † |
| `pw` | `int` | Width of the glyph-atlas bitmap. † |
| `ph` | `int` | bitmap to be filled in |
| `first_char` | `int` | Unicode code point of the first character in the range. † |
| `num_chars` | `int` | characters to bake |
| `chardata` | `@stbtt_bakedchar` | Glyph metrics and atlas-placement records for the baked or packed characters. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_BakeFontBitmap ( const unsigned char * data , int offset , float pixel_height , unsigned char * pixels , int pw , int ph , int first_char , int num_chars , stbtt_bakedchar * chardata )
```

**Native result:** `int`.

**Call shape [`stbtt_BakeFontBitmap`](../text.lm2#L1812):**

```lm2
text\font\stb\stbtt_BakeFontBitmap(input_data input_offset input_pixel_height input_pixels input_pw input_ph input_first_char input_num_chars input_chardata)
```

**Implementation in header:** [stb_truetype.h:5179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5179) · [LMX adapter: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1794)

Source: [stb_truetype.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-537) · [LMX adapter: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1794) · [stb_truetype.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-537) · [LMX adapter: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1794) · [stb_truetype.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-540) · [LMX adapter: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1794) · [stb_truetype.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-539) · [LMX adapter: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1794) · [stb_truetype.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-538) · [LMX adapter: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1794)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:537 (stb: stbtt_BakeFontBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-537) · [LMX adapter: text.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1794)


<a id="method-capi_ba1ec8be22fdecc7"></a>
## `stbtt_CompareUTF8toUTF16_bigendian`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: @char` | UTF-8 string used as the first comparison operand. † |
| `len1` | `int` | Length of the UTF-8 string in bytes. † |
| `s2` | `const: @char` | Big-endian UTF-16 string used as the second comparison operand. † |
| `len2` | `int` | Length of the UTF-16 data in bytes. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_CompareUTF8toUTF16_bigendian ( const char * s1 , int len1 , const char * s2 , int len2 )
```

**Native result:** `int`.

**Call shape [`stbtt_CompareUTF8toUTF16_bigendian`](../text.lm2#L1738):**

```lm2
text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(input_s1 input_len1 input_s2 input_len2)
```

**Implementation in header:** [stb_truetype.h:5206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5206) · [LMX adapter: text.lm2:1727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1727)

Source: [stb_truetype.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1049) · [LMX adapter: text.lm2:1727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1727) · [stb_truetype.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1049) · [LMX adapter: text.lm2:1727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1727)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:1049 (stb: stbtt_CompareUTF8toUTF16_bigendian)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1049) · [LMX adapter: text.lm2:1727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1727)


<a id="method-capi_7ce163514c6fa80a"></a>
## `stbtt_FindGlyphIndex`

Given an offset into the file that defines a font, this function builds the necessary cached info for the rest of the system. You must allocate the stbtt_fontinfo yourself, and stbtt_InitFont will fill it out. You don't need to do anything special to free it, because the contents are pure value data with no additional data structures. Returns 0 on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `unicode_codepoint` | `int` | Unicode code point whose glyph is accessed. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_FindGlyphIndex ( const stbtt_fontinfo * info , int unicode_codepoint )
```

**Native result:** `int`.

**Call shape [`stbtt_FindGlyphIndex`](../text.lm2#L2040):**

```lm2
text\font\stb\stbtt_FindGlyphIndex(input_info input_unicode_codepoint)
```

<details>
<summary>Details from the library documentation</summary>

///////////////////////////////////////////////////////////////////////////

CHARACTER TO GLYPH-INDEX CONVERSION

</details>

**Implementation in header:** [stb_truetype.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1525) · [LMX adapter: text.lm2:2029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2029)

Source: [stb_truetype.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-738) · [LMX adapter: text.lm2:2029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2029) · [stb_truetype.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-749) · [LMX adapter: text.lm2:2029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:749 (stb: stbtt_FindGlyphIndex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-749) · [LMX adapter: text.lm2:2029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2029)


<a id="method-capi_1d388d4ec20cd9ff"></a>
## `stbtt_FindMatchingFont`

These functions compute a discretized SDF field for a single character, suitable for storing in a single-channel texture, sampling with bilinear filtering, and testing against larger than some threshold to produce scalable fonts. info -- the font scale -- controls the size of the resulting SDF bitmap, same as it would be creating a regular bitmap glyph/codepoint -- the character to generate the SDF for padding -- extra "pixels" around the character which are filled with the distance to the character (not 0), which allows effects like bit outlines onedge_value -- value 0-255 to test the SDF against to reconstruct the character (i.e. the isocontour of the character) pixel_dist_scale -- what value the SDF should increase by when moving one SDF "pixel" away from the edge (on the 0..255 scale) if positive, > onedge_value is inside; if negative, < onedge_value is inside width,height -- output height & width of the SDF bitmap (including padding) xoff,yoff -- output origin of the character return value -- a 2D array of bytes 0..255, width*height in size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fontdata` | `const: @uchar` | Bytes of the TrueType/OpenType font or font collection. † |
| `name` | `const: @char` | Font name to find within the font data. † |
| `flags` | `int` | Style flags constraining the font-name match. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_FindMatchingFont ( const unsigned char * fontdata , const char * name , int flags )
```

**Native result:** `int`.

**Call shape [`stbtt_FindMatchingFont`](../text.lm2#L1756):**

```lm2
text\font\stb\stbtt_FindMatchingFont(input_fontdata input_name input_flags)
```

<details>
<summary>Details from the library documentation</summary>

These functions compute a discretized SDF field for a single character, suitable for storing in a single-channel texture, sampling with bilinear filtering, and testing against larger than some threshold to produce scalable fonts. info -- the font scale -- controls the size of the resulting SDF bitmap, same as it would be creating a regular bitmap glyph/codepoint -- the character to generate the SDF for padding -- extra "pixels" around the character which are filled with the distance to the character (not 0), which allows effects like bit outlines onedge_value -- value 0-255 to test the SDF against to reconstruct the character (i.e. the isocontour of the character) pixel_dist_scale -- what value the SDF should increase by when moving one SDF "pixel" away from the edge (on the 0..255 scale) if positive, > onedge_value is inside; if negative, < onedge_value is inside width,height -- output height & width of the SDF bitmap (including padding) xoff,yoff -- output origin of the character return value -- a 2D array of bytes 0..255, width*height in size

pixel_dist_scale & onedge_value are a scale & bias that allows you to make
optimal use of the limited 0..255 for your application, trading off precision
and special effects. SDF values outside the range 0..255 are clamped to 0..255.

Example:
scale = stbtt_ScaleForPixelHeight(22)
padding = 5
onedge_value = 180
pixel_dist_scale = 180/5.0 = 36.0

This will create an SDF bitmap in which the character is about 22 pixels
high but the whole bitmap is about 22+5+5=32 pixels high. To produce a filled
shape, sample the SDF at each pixel and fill the pixel if the SDF value
is greater than or equal to 180/255. (You'll actually want to antialias,
which is beyond the scope of this example.) Additionally, you can compute
offset outlines (e.g. to stroke the character border inside & outside,
or only outside). For example, to fill outside the character up to 3 SDF
pixels, you would compare against (180-36.0*3)/255 = 72/255.

The above
choice of variables maps a range from 5 pixels outside the shape to
2 pixels inside the shape to 0..255; this is intended primarily for apply
outside effects only (the interior range is needed to allow proper
antialiasing of the font at *smaller* sizes)

The function computes the SDF analytically at each SDF pixel, not by e.g.
building a higher-res bitmap and approximating it. In theory the quality
should be as high as possible for an SDF of this size & representation, but
unclear if this is true in practice (perhaps building a higher-res bitmap
and computing from that can allow drop-out prevention).

The algorithm has not been optimized at all, so expect it to be slow
if computing lots of characters or very large sizes.

///////////////////////////////////////////////////////////////////////////

Finding the right font...

You should really just solve this offline, keep your own tables
of what font is what, and don't try to get it out of the .ttf file.
That's because getting it out of the .ttf file is really hard, because
the names in the file can appear in many possible encodings, in many
possible languages, and e.g. if you need a case-insensitive comparison,
the details of that depend on the encoding & language in a complex way
(actually underspecified in truetype, but also gigantic).

But you can use the provided functions in two possible ways:
stbtt_FindMatchingFont() will use *case-sensitive* comparisons on
unicode-encoded names to try to find the font you want;
you can run this before calling stbtt_InitFont()

stbtt_GetFontNameString() lets you get any of the various strings
from the file yourself and do your own comparisons on them.
You have to have called stbtt_InitFont() first.

</details>

**Implementation in header:** [stb_truetype.h:5201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5201) · [LMX adapter: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1743)

Source: [stb_truetype.h:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-967) · [LMX adapter: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1743) · [stb_truetype.h:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1038) · [LMX adapter: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1743) · [stb_truetype.h:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1038) · [LMX adapter: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1743)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:1038 (stb: stbtt_FindMatchingFont)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1038) · [LMX adapter: text.lm2:1743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1743)


<a id="method-capi_34837e5b78113425"></a>
## `stbtt_FindSVGDoc`

frees the data allocated above

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `gl` | `int` | Glyph index whose SVG document is requested. † |

**LMX result type:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_FindSVGDoc ( const stbtt_fontinfo * info , int gl )
```

**Native result:** `unsigned char *`.

**Call shape [`stbtt_FindSVGDoc`](../text.lm2#L2014):**

```lm2
text\font\stb\stbtt_FindSVGDoc(input_info input_gl)
```

**Implementation in header:** [stb_truetype.h:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2790) · [LMX adapter: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2006)

Source: [stb_truetype.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-875) · [LMX adapter: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2006) · [stb_truetype.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-877) · [LMX adapter: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2006) · [stb_truetype.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-877) · [LMX adapter: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2006)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:877 (stb: stbtt_FindSVGDoc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-877) · [LMX adapter: text.lm2:2006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2006)


<a id="method-capi_54f6f7d976b3da29"></a>
## `stbtt_FreeBitmap`

fills svg with the character's SVG data. returns data size or 0 if SVG not found.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bitmap` | `@uchar` | Previously allocated glyph bitmap or distance-field storage to release. † |
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

```c
STBTT_DEF void stbtt_FreeBitmap ( unsigned char * bitmap , void * userdata )
```

**Native result:** `void`.

**Call shape [`stbtt_FreeBitmap`](../text.lm2#L2763):**

```lm2
text\font\stb\stbtt_FreeBitmap(input_bitmap input_userdata)
```

<details>
<summary>Details from the library documentation</summary>

///////////////////////////////////////////////////////////////////////////

BITMAP RENDERING

</details>

**Implementation in header:** [stb_truetype.h:3823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3823) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756)

Source: [stb_truetype.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-880) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756) · [stb_truetype.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-888) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756) · [stb_truetype.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-888) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:888 (stb: stbtt_FreeBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-888) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756)


<a id="method-capi_b83cb527a23b4f75"></a>
## `stbtt_FreeSDF`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bitmap` | `@uchar` | Previously allocated glyph bitmap or distance-field storage to release. † |
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

```c
STBTT_DEF void stbtt_FreeSDF ( unsigned char * bitmap , void * userdata )
```

**Native result:** `void`.

**Call shape [`stbtt_FreeSDF`](../text.lm2#L2769):**

```lm2
text\font\stb\stbtt_FreeSDF(input_bitmap input_userdata)
```

**Implementation in header:** [stb_truetype.h:4889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4889) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756)

Source: [stb_truetype.h:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-962) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756) · [stb_truetype.h:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-962) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:962 (stb: stbtt_FreeSDF)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-962) · [LMX adapter: text.lm2:2756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2756)


<a id="method-capi_a1664a7c19edeba7"></a>
## `stbtt_FreeShape`

returns # of vertices and fills *vertices with the pointer to them these are expressed in "unscaled" coordinates

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `vertices` | `@stbtt_vertex` | Previously allocated glyph-outline vertex array to release. † |

```c
STBTT_DEF void stbtt_FreeShape ( const stbtt_fontinfo * info , stbtt_vertex * vertices )
```

**Native result:** `void`.

**Call shape [`stbtt_FreeShape`](../text.lm2#L2416):**

```lm2
text\font\stb\stbtt_FreeShape(input_info input_vertices)
```

<details>
<summary>Details from the library documentation</summary>

The shape is a series of contours. Each one starts with
a STBTT_moveto, then consists of a series of mixed
STBTT_lineto and STBTT_curveto segments. A lineto
draws a line from previous endpoint to its x,y; a curveto
draws a quadratic bezier from previous endpoint to
its x,y, using cx,cy as the bezier control point.

</details>

**Implementation in header:** [stb_truetype.h:2785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2785) · [LMX adapter: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2409)

Source: [stb_truetype.h:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-864) · [LMX adapter: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2409) · [stb_truetype.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-874) · [LMX adapter: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2409) · [stb_truetype.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-874) · [LMX adapter: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2409)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:874 (stb: stbtt_FreeShape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-874) · [LMX adapter: text.lm2:2409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2409)


<a id="method-capi_76c8c0417902bfe2"></a>
## `stbtt_GetBakedQuad`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chardata` | `const: @stbtt_bakedchar` | Glyph metrics and atlas-placement records for the baked or packed characters. † |
| `pw` | `int` | Width of the glyph-atlas bitmap. † |
| `ph` | `int` | same data as above |
| `char_index` | `int` | character to display |
| `xpos` | `@float` | Current text-pen x position, updated by the glyph advance. † |
| `ypos` | `@float` | pointers to current position in screen pixel space |
| `q` | `@stbtt_aligned_quad` | output: quad to draw |
| `opengl_fillrule` | `int` | Rasterization convention used to align the glyph quad to pixels. † |

```c
STBTT_DEF void stbtt_GetBakedQuad ( const stbtt_bakedchar * chardata , int pw , int ph , int char_index , float * xpos , float * ypos , stbtt_aligned_quad * q , int opengl_fillrule )
```

**Native result:** `void`.

**Call shape [`stbtt_GetBakedQuad`](../text.lm2#L1833):**

```lm2
text\font\stb\stbtt_GetBakedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_opengl_fillrule)
```

**Implementation in header:** [stb_truetype.h:3974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3974) · [LMX adapter: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1817)

Source: [stb_truetype.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-553) · [LMX adapter: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1817) · [stb_truetype.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-554) · [LMX adapter: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1817) · [stb_truetype.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-553) · [LMX adapter: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1817) · [stb_truetype.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-556) · [LMX adapter: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1817) · [stb_truetype.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-555) · [LMX adapter: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1817)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:553 (stb: stbtt_GetBakedQuad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-553) · [LMX adapter: text.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1817)


<a id="method-capi_b2fcb8f5df8f3f61"></a>
## `stbtt_GetCodepointBitmap`

frees the bitmap allocated below

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `width` | `@int` | Result location for the generated glyph image width. † |
| `height` | `@int` | Result location for the generated glyph image height. † |
| `xoff` | `@int` | Horizontal offset of the glyph or bitmap. † |
| `yoff` | `@int` | Vertical offset of the glyph or bitmap. † |

**LMX result type:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetCodepointBitmap ( const stbtt_fontinfo * info , float scale_x , float scale_y , int codepoint , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Call shape [`stbtt_GetCodepointBitmap`](../text.lm2#L1933):**

```lm2
text\font\stb\stbtt_GetCodepointBitmap(input_info input_scale_x input_scale_y input_codepoint input_width input_height input_xoff input_yoff)
```

**Implementation in header:** [stb_truetype.h:3912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3912) · [LMX adapter: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1917)

Source: [stb_truetype.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-889) · [LMX adapter: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1917) · [stb_truetype.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-891) · [LMX adapter: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1917) · [stb_truetype.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-891) · [LMX adapter: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1917)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:891 (stb: stbtt_GetCodepointBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-891) · [LMX adapter: text.lm2:1917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1917)


<a id="method-capi_0fa04ae3cf9e49ac"></a>
## `stbtt_GetCodepointBitmapBox`

same as stbtt_MakeCodepointBitmapSubpixel, but prefiltering is performed (see stbtt_PackSetOversampling)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `ix0` | `@int` | Result location for the minimum x coordinate of the glyph bitmap bounds. † |
| `iy0` | `@int` | Result location for the minimum y coordinate of the glyph bitmap bounds. † |
| `ix1` | `@int` | Result location for the maximum x coordinate of the glyph bitmap bounds. † |
| `iy1` | `@int` | Result location for the maximum y coordinate of the glyph bitmap bounds. † |

```c
STBTT_DEF void stbtt_GetCodepointBitmapBox ( const stbtt_fontinfo * font , int codepoint , float scale_x , float scale_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Native result:** `void`.

**Call shape [`stbtt_GetCodepointBitmapBox`](../text.lm2#L2131):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBox(input_font input_codepoint input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
```

**Implementation in header:** [stb_truetype.h:2862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2862) · [LMX adapter: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2116)

Source: [stb_truetype.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-915) · [LMX adapter: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2116) · [stb_truetype.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-918) · [LMX adapter: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2116) · [stb_truetype.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-918) · [LMX adapter: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:918 (stb: stbtt_GetCodepointBitmapBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-918) · [LMX adapter: text.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2116)


<a id="method-capi_abc6931c06e702cc"></a>
## `stbtt_GetCodepointBitmapBoxSubpixel`

get the bbox of the bitmap centered around the glyph origin; so the bitmap width is ix1-ix0, height is iy1-iy0, and location to place the bitmap top left is (leftSideBearing*scale,iy0). (Note that the bitmap uses y-increases-down, but the shape uses y-increases-up, so CodepointBitmapBox and CodepointBox are inverted.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | Vertical offset of the glyph or bitmap. † |
| `ix0` | `@int` | Result location for the minimum x coordinate of the glyph bitmap bounds. † |
| `iy0` | `@int` | Result location for the minimum y coordinate of the glyph bitmap bounds. † |
| `ix1` | `@int` | Result location for the maximum x coordinate of the glyph bitmap bounds. † |
| `iy1` | `@int` | Result location for the maximum y coordinate of the glyph bitmap bounds. † |

```c
STBTT_DEF void stbtt_GetCodepointBitmapBoxSubpixel ( const stbtt_fontinfo * font , int codepoint , float scale_x , float scale_y , float shift_x , float shift_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Native result:** `void`.

**Call shape [`stbtt_GetCodepointBitmapBoxSubpixel`](../text.lm2#L2091):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(input_font input_codepoint input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
```

**Implementation in header:** [stb_truetype.h:2857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2857) · [LMX adapter: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2072)

Source: [stb_truetype.h:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-919) · [LMX adapter: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2072) · [stb_truetype.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-925) · [LMX adapter: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2072) · [stb_truetype.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-925) · [LMX adapter: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2072)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:925 (stb: stbtt_GetCodepointBitmapBoxSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-925) · [LMX adapter: text.lm2:2072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2072)


<a id="method-capi_45c81b55e7b4835b"></a>
## `stbtt_GetCodepointBitmapSubpixel`

allocates a large-enough single-channel 8bpp bitmap and renders the specified character/glyph at the specified scale into it, with antialiasing. 0 is no coverage (transparent), 255 is fully covered (opaque). *width & *height are filled out with the width & height of the bitmap, which is stored left-to-right, top-to-bottom.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | Vertical offset of the glyph or bitmap. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `width` | `@int` | Result location for the generated glyph image width. † |
| `height` | `@int` | Result location for the generated glyph image height. † |
| `xoff` | `@int` | Horizontal offset of the glyph or bitmap. † |
| `yoff` | `@int` | Vertical offset of the glyph or bitmap. † |

**LMX result type:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetCodepointBitmapSubpixel ( const stbtt_fontinfo * info , float scale_x , float scale_y , float shift_x , float shift_y , int codepoint , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Call shape [`stbtt_GetCodepointBitmapSubpixel`](../text.lm2#L1891):**

```lm2
text\font\stb\stbtt_GetCodepointBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint input_width input_height input_xoff input_yoff)
```

<details>
<summary>Details from the library documentation</summary>

xoff/yoff are the offset it pixel space from the glyph origin to the top-left of the bitmap

</details>

**Implementation in header:** [stb_truetype.h:3897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3897) · [LMX adapter: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1871)

Source: [stb_truetype.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-892) · [LMX adapter: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1871) · [stb_truetype.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-900) · [LMX adapter: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1871) · [stb_truetype.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-900) · [LMX adapter: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1871)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:900 (stb: stbtt_GetCodepointBitmapSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-900) · [LMX adapter: text.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1871)


<a id="method-capi_9aac3fcb8f60a71b"></a>
## `stbtt_GetCodepointBox`

an additional amount to add to the 'advance' value between ch1 and ch2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `x0` | `@int` | Result location for the minimum x coordinate of the font/glyph bounds. † |
| `y0` | `@int` | Result location for the minimum y coordinate of the font/glyph bounds. † |
| `x1` | `@int` | Result location for the maximum x coordinate of the font/glyph bounds. † |
| `y1` | `@int` | Result location for the maximum y coordinate of the font/glyph bounds. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointBox ( const stbtt_fontinfo * info , int codepoint , int * x0 , int * y0 , int * x1 , int * y1 )
```

**Native result:** `int`.

**Call shape [`stbtt_GetCodepointBox`](../text.lm2#L2237):**

```lm2
text\font\stb\stbtt_GetCodepointBox(input_info input_codepoint input_x0 input_y0 input_x1 input_y1)
```

**Implementation in header:** [stb_truetype.h:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1687) · [LMX adapter: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2224)

Source: [stb_truetype.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-810) · [LMX adapter: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2224) · [stb_truetype.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-812) · [LMX adapter: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2224) · [stb_truetype.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-812) · [LMX adapter: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2224)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:812 (stb: stbtt_GetCodepointBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-812) · [LMX adapter: text.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2224)


<a id="method-capi_a9204f079e2ed5f9"></a>
## `stbtt_GetCodepointHMetrics`

the underline position and thickness as defined in the "post" table

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `advanceWidth` | `@int` | Horizontal advance of the glyph. † |
| `leftSideBearing` | `@int` | Distance from the glyph origin to its left outline boundary. † |

```c
STBTT_DEF void stbtt_GetCodepointHMetrics ( const stbtt_fontinfo * info , int codepoint , int * advanceWidth , int * leftSideBearing )
```

**Native result:** `void`.

**Call shape [`stbtt_GetCodepointHMetrics`](../text.lm2#L2192):**

```lm2
text\font\stb\stbtt_GetCodepointHMetrics(input_info input_codepoint input_advanceWidth input_leftSideBearing)
```

<details>
<summary>Details from the library documentation</summary>

Returns 1 on success (table present), 0 on failure.

</details>

**Implementation in header:** [stb_truetype.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2714) · [LMX adapter: text.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2182)

Source: [stb_truetype.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-800) · [LMX adapter: text.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2182) · [stb_truetype.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-804) · [LMX adapter: text.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:804 (stb: stbtt_GetCodepointHMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-804) · [LMX adapter: text.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2182)


<a id="method-capi_113d407437c1314f"></a>
## `stbtt_GetCodepointKernAdvance`

leftSideBearing is the offset from the current horizontal position to the left edge of the character advanceWidth is the offset from the current horizontal position to the next horizontal position these are expressed in unscaled coordinates

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `ch1` | `int` | First Unicode code point of the kerning pair. † |
| `ch2` | `int` | Second Unicode code point of the kerning pair. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointKernAdvance ( const stbtt_fontinfo * info , int ch1 , int ch2 )
```

**Native result:** `int`.

**Call shape [`stbtt_GetCodepointKernAdvance`](../text.lm2#L2165):**

```lm2
text\font\stb\stbtt_GetCodepointKernAdvance(input_info input_ch1 input_ch2)
```

**Implementation in header:** [stb_truetype.h:2707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2707) · [LMX adapter: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2154)

Source: [stb_truetype.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-805) · [LMX adapter: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2154) · [stb_truetype.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-809) · [LMX adapter: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2154) · [stb_truetype.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-809) · [LMX adapter: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:809 (stb: stbtt_GetCodepointKernAdvance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-809) · [LMX adapter: text.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2154)


<a id="method-capi_c81c40eb31d4d962"></a>
## `stbtt_GetCodepointSDF`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `scale` | `float` | Scale mapping font coordinates to SDF pixels. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `padding` | `int` | Extra border around the glyph distance field. † |
| `onedge_value` | `uchar` | Encoded distance-field value corresponding to the glyph outline. † |
| `pixel_dist_scale` | `float` | Change in the encoded SDF value per pixel of signed distance. † |
| `width` | `@int` | Result location for the generated glyph image width. † |
| `height` | `@int` | Result location for the generated glyph image height. † |
| `xoff` | `@int` | Horizontal offset of the glyph or bitmap. † |
| `yoff` | `@int` | Vertical offset of the glyph or bitmap. † |

**LMX result type:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetCodepointSDF ( const stbtt_fontinfo * info , float scale , int codepoint , int padding , unsigned char onedge_value , float pixel_dist_scale , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Call shape [`stbtt_GetCodepointSDF`](../text.lm2#L1977):**

```lm2
text\font\stb\stbtt_GetCodepointSDF(input_info input_scale input_codepoint input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
```

**Implementation in header:** [stb_truetype.h:4884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4884) · [LMX adapter: text.lm2:1958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1958)

Source: [stb_truetype.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-966) · [LMX adapter: text.lm2:1958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1958) · [stb_truetype.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-966) · [LMX adapter: text.lm2:1958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1958)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:966 (stb: stbtt_GetCodepointSDF)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-966) · [LMX adapter: text.lm2:1958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1958)


<a id="method-capi_3307e57ef7bbf927"></a>
## `stbtt_GetCodepointSVG`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `unicode_codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `svg` | `const: @@char` | Result location for the glyph SVG document data. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointSVG ( const stbtt_fontinfo * info , int unicode_codepoint , const char * * svg )
```

**Native result:** `int`.

**Call shape [`stbtt_GetCodepointSVG`](../text.lm2#L2067):**

```lm2
text\font\stb\stbtt_GetCodepointSVG(input_info input_unicode_codepoint input_svg)
```

**Implementation in header:** [stb_truetype.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2824) · [LMX adapter: text.lm2:2058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2058)

Source: [stb_truetype.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-878) · [LMX adapter: text.lm2:2058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2058) · [stb_truetype.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-878) · [LMX adapter: text.lm2:2058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2058)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:878 (stb: stbtt_GetCodepointSVG)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-878) · [LMX adapter: text.lm2:2058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2058)


<a id="method-capi_9a6724ce88b93923"></a>
## `stbtt_GetCodepointShape`

returns non-zero if nothing is drawn for this glyph

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `unicode_codepoint` | `int` | Unicode code point whose glyph is accessed. † |
| `vertices` | `@@stbtt_vertex` | Result location for the glyph-outline vertex array. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetCodepointShape ( const stbtt_fontinfo * info , int unicode_codepoint , stbtt_vertex * * vertices )
```

**Native result:** `int`.

**Call shape [`stbtt_GetCodepointShape`](../text.lm2#L2281):**

```lm2
text\font\stb\stbtt_GetCodepointShape(input_info input_unicode_codepoint input_vertices)
```

**Implementation in header:** [stb_truetype.h:1635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1635) · [LMX adapter: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2271)

Source: [stb_truetype.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-860) · [LMX adapter: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2271) · [stb_truetype.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-862) · [LMX adapter: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2271) · [stb_truetype.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-862) · [LMX adapter: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2271)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:862 (stb: stbtt_GetCodepointShape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-862) · [LMX adapter: text.lm2:2271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2271)


<a id="method-capi_0f3421ec8b0096aa"></a>
## `stbtt_GetFontBoundingBox`

analogous to GetFontVMetrics, but returns the "typographic" values from the OS/2 table (specific to MS/Windows TTF files).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `x0` | `@int` | Result location for the minimum x coordinate of the font/glyph bounds. † |
| `y0` | `@int` | Result location for the minimum y coordinate of the font/glyph bounds. † |
| `x1` | `@int` | Result location for the maximum x coordinate of the font/glyph bounds. † |
| `y1` | `@int` | Result location for the maximum y coordinate of the font/glyph bounds. † |

```c
STBTT_DEF void stbtt_GetFontBoundingBox ( const stbtt_fontinfo * info , int * x0 , int * y0 , int * x1 , int * y1 )
```

**Native result:** `void`.

**Call shape [`stbtt_GetFontBoundingBox`](../text.lm2#L2390):**

```lm2
text\font\stb\stbtt_GetFontBoundingBox(input_info input_x0 input_y0 input_x1 input_y1)
```

<details>
<summary>Details from the library documentation</summary>

Returns 1 on success (table present), 0 on failure.

</details>

**Implementation in header:** [stb_truetype.h:2749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2749) · [LMX adapter: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2379)

Source: [stb_truetype.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-791) · [LMX adapter: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2379) · [stb_truetype.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-796) · [LMX adapter: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2379) · [stb_truetype.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-796) · [LMX adapter: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2379)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:796 (stb: stbtt_GetFontBoundingBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-796) · [LMX adapter: text.lm2:2379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2379)


<a id="method-capi_3e5fd449fa1ed91d"></a>
## `stbtt_GetFontHMetrics`

ascent is the coordinate above the baseline the font extends; descent is the coordinate below the baseline the font extends (i.e. it is typically negative) lineGap is the spacing between one row's descent and the next row's ascent... so you should advance the vertical position by "*ascent - *descent + *lineGap" these are expressed in unscaled coordinates, so you must multiply by the scale factor for a given size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `vertTypoAscender` | `@int` | Result location for the vertical typographic ascender metric. † |
| `vertTypoDescender` | `@int` | Result location for the vertical typographic descender metric. † |
| `vertTypoLineGap` | `@int` | Result location for the vertical typographic line gap. † |

```c
STBTT_DEF void stbtt_GetFontHMetrics ( const stbtt_fontinfo * info , int * vertTypoAscender , int * vertTypoDescender , int * vertTypoLineGap )
```

**Native result:** `void`.

**Call shape [`stbtt_GetFontHMetrics`](../text.lm2#L2374):**

```lm2
text\font\stb\stbtt_GetFontHMetrics(input_info input_vertTypoAscender input_vertTypoDescender input_vertTypoLineGap)
```

**Implementation in header:** [stb_truetype.h:2731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2731) · [LMX adapter: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2362)

Source: [stb_truetype.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-780) · [LMX adapter: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2362) · [stb_truetype.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-787) · [LMX adapter: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2362) · [stb_truetype.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-787) · [LMX adapter: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2362)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:787 (stb: stbtt_GetFontHMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-787) · [LMX adapter: text.lm2:2362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2362)


<a id="method-capi_b7d3d3b0e0ccc2fa"></a>
## `stbtt_GetFontNameDefault`

returns the string (which may be big-endian double byte, e.g. for unicode) and puts the length in bytes in *length.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `output_buffer` | `@char` | Destination buffer for the selected default font name. † |
| `output_buffer_len` | `size_t` | Length or extent of the data referenced by `output_buffer`. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetFontNameDefault ( const stbtt_fontinfo * font , char * output_buffer , size_t output_buffer_len )
```

**Native result:** `int`.

**Call shape [`stbtt_GetFontNameDefault`](../text.lm2#L2297):**

```lm2
text\font\stb\stbtt_GetFontNameDefault(input_font input_output_buffer input_output_buffer_len)
```

<details>
<summary>Details from the library documentation</summary>

some of the values for the IDs are below; for more see the truetype spec:
https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6name.html
http://www.microsoft.com/typography/otspec/name.htm

</details>

**Implementation in header:** [stb_truetype.h:5041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5041) · [LMX adapter: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2286)

Source: [stb_truetype.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1054) · [LMX adapter: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2286) · [stb_truetype.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1061) · [LMX adapter: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2286) · [stb_truetype.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1061) · [LMX adapter: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2286)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:1061 (stb: stbtt_GetFontNameDefault)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1061) · [LMX adapter: text.lm2:2286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2286)


<a id="method-capi_a7978dd191a94fd7"></a>
## `stbtt_GetFontNameString`

returns 1/0 whether the first string interpreted as utf8 is identical to the second string interpreted as big-endian utf16... useful for strings from next func

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `length` | `@int` | Result location for the byte length of the selected font-name record. † |
| `platformID` | `int` | Platform identifier selecting the font-name record. † |
| `encodingID` | `int` | Encoding identifier selecting the font-name record. † |
| `languageID` | `int` | Language identifier selecting the font-name record. † |
| `nameID` | `int` | Name-record category identifier. † |

**LMX result type:** `const: @char`.

```c
STBTT_DEF const char * stbtt_GetFontNameString ( const stbtt_fontinfo * font , int * length , int platformID , int encodingID , int languageID , int nameID )
```

**Native result:** `const char *`.

**Call shape [`stbtt_GetFontNameString`](../text.lm2#L2316):**

```lm2
text\font\stb\stbtt_GetFontNameString(input_font input_length input_platformID input_encodingID input_languageID input_nameID)
```

**Implementation in header:** [stb_truetype.h:4946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4946) · [LMX adapter: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2302)

Source: [stb_truetype.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1050) · [LMX adapter: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2302) · [stb_truetype.h:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1053) · [LMX adapter: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2302) · [stb_truetype.h:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1053) · [LMX adapter: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:1053 (stb: stbtt_GetFontNameString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1053) · [LMX adapter: text.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2302)


<a id="method-capi_a63cb12e8e481b00"></a>
## `stbtt_GetFontOffsetForIndex`

This function will determine the number of fonts in a font file. TrueType collection (.ttc) files may contain multiple fonts, while TrueType font (.ttf) files only contain one font. The number of fonts can be used for indexing with the previous function where the index is between zero and one less than the total fonts. If an error occurs, -1 is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uchar` | Bytes of the TrueType/OpenType font or font collection. † |
| `index` | `int` | Font index within the input font collection. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetFontOffsetForIndex ( const unsigned char * data , int index )
```

**Native result:** `int`.

**Call shape [`stbtt_GetFontOffsetForIndex`](../text.lm2#L1772):**

```lm2
text\font\stb\stbtt_GetFontOffsetForIndex(input_data input_index)
```

**Implementation in header:** [stb_truetype.h:5186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5186) · [LMX adapter: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1761)

Source: [stb_truetype.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-702) · [LMX adapter: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1761) · [stb_truetype.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-708) · [LMX adapter: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1761) · [stb_truetype.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-708) · [LMX adapter: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1761)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:708 (stb: stbtt_GetFontOffsetForIndex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-708) · [LMX adapter: text.lm2:1761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1761)


<a id="method-capi_a8c582c985c251ae"></a>
## `stbtt_GetFontUnderlineMetrics`

the bounding box around all possible characters

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `position` | `@int` | Result location for the font underline position. † |
| `thickness` | `@int` | Result location for the font underline thickness. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetFontUnderlineMetrics ( const stbtt_fontinfo * info , int * position , int * thickness )
```

**Native result:** `int`.

**Call shape [`stbtt_GetFontUnderlineMetrics`](../text.lm2#L2330):**

```lm2
text\font\stb\stbtt_GetFontUnderlineMetrics(input_info input_position input_thickness)
```

**Implementation in header:** [stb_truetype.h:2757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2757) · [LMX adapter: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321)

Source: [stb_truetype.h:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-797) · [LMX adapter: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321) · [stb_truetype.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-799) · [LMX adapter: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321) · [stb_truetype.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-799) · [LMX adapter: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:799 (stb: stbtt_GetFontUnderlineMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-799) · [LMX adapter: text.lm2:2321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2321)


<a id="method-capi_b0a4056c7052fe65"></a>
## `stbtt_GetFontVMetrics`

computes a scale factor to produce a font whose EM size is mapped to 'pixels' tall. This is probably what traditional APIs compute, but I'm not positive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `ascent` | `@int` | Font ascent metric. † |
| `descent` | `@int` | Font descent metric. † |
| `lineGap` | `@int` | Additional line-spacing metric of the font. † |

```c
STBTT_DEF void stbtt_GetFontVMetrics ( const stbtt_fontinfo * info , int * ascent , int * descent , int * lineGap )
```

**Native result:** `void`.

**Call shape [`stbtt_GetFontVMetrics`](../text.lm2#L2345):**

```lm2
text\font\stb\stbtt_GetFontVMetrics(input_info input_ascent input_descent input_lineGap)
```

**Implementation in header:** [stb_truetype.h:2724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2724) · [LMX adapter: text.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2335)

Source: [stb_truetype.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-775) · [LMX adapter: text.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2335) · [stb_truetype.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-779) · [LMX adapter: text.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:779 (stb: stbtt_GetFontVMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-779) · [LMX adapter: text.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2335)


<a id="method-capi_013af1b2b2453109"></a>
## `stbtt_GetFontVMetricsOS2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `typoAscent` | `@int` | Font ascent metric. † |
| `typoDescent` | `@int` | Font descent metric. † |
| `typoLineGap` | `@int` | Additional line-spacing metric of the font. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetFontVMetricsOS2 ( const stbtt_fontinfo * info , int * typoAscent , int * typoDescent , int * typoLineGap )
```

**Native result:** `int`.

**Call shape [`stbtt_GetFontVMetricsOS2`](../text.lm2#L2358):**

```lm2
text\font\stb\stbtt_GetFontVMetricsOS2(input_info input_typoAscent input_typoDescent input_typoLineGap)
```

**Implementation in header:** [stb_truetype.h:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2738) · [LMX adapter: text.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2349)

Source: [stb_truetype.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-790) · [LMX adapter: text.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2349)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:790 (stb: stbtt_GetFontVMetricsOS2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-790) · [LMX adapter: text.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2349)


<a id="method-capi_fa89d79d6f8641eb"></a>
## `stbtt_GetGlyphBitmap`

same as stbtt_GetCodepointBitmapBox, but you can specify a subpixel shift for the character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `glyph` | `int` | Index of the glyph within the font. † |
| `width` | `@int` | Result location for the generated glyph image width. † |
| `height` | `@int` | Result location for the generated glyph image height. † |
| `xoff` | `@int` | Horizontal offset of the glyph or bitmap. † |
| `yoff` | `@int` | Vertical offset of the glyph or bitmap. † |

**LMX result type:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetGlyphBitmap ( const stbtt_fontinfo * info , float scale_x , float scale_y , int glyph , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Call shape [`stbtt_GetGlyphBitmap`](../text.lm2#L1953):**

```lm2
text\font\stb\stbtt_GetGlyphBitmap(input_info input_scale_x input_scale_y input_glyph input_width input_height input_xoff input_yoff)
```

<details>
<summary>Details from the library documentation</summary>

the following functions are equivalent to the above functions, but operate
on glyph indices instead of Unicode codepoints (for efficiency)

</details>

**Implementation in header:** [stb_truetype.h:3868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3868) · [LMX adapter: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1937)

Source: [stb_truetype.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-926) · [LMX adapter: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1937) · [stb_truetype.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-931) · [LMX adapter: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1937) · [stb_truetype.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-931) · [LMX adapter: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1937)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:931 (stb: stbtt_GetGlyphBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-931) · [LMX adapter: text.lm2:1937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1937)


<a id="method-capi_83c3387019b897ff"></a>
## `stbtt_GetGlyphBitmapBox`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `glyph` | `int` | Index of the glyph within the font. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `ix0` | `@int` | Result location for the minimum x coordinate of the glyph bitmap bounds. † |
| `iy0` | `@int` | Result location for the minimum y coordinate of the glyph bitmap bounds. † |
| `ix1` | `@int` | Result location for the maximum x coordinate of the glyph bitmap bounds. † |
| `iy1` | `@int` | Result location for the maximum y coordinate of the glyph bitmap bounds. † |

```c
STBTT_DEF void stbtt_GetGlyphBitmapBox ( const stbtt_fontinfo * font , int glyph , float scale_x , float scale_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Native result:** `void`.

**Call shape [`stbtt_GetGlyphBitmapBox`](../text.lm2#L2149):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBox(input_font input_glyph input_scale_x input_scale_y input_ix0 input_iy0 input_ix1 input_iy1)
```

**Implementation in header:** [stb_truetype.h:2852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2852) · [LMX adapter: text.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2135)

Source: [stb_truetype.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-936) · [LMX adapter: text.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2135) · [stb_truetype.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-936) · [LMX adapter: text.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2135)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:936 (stb: stbtt_GetGlyphBitmapBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-936) · [LMX adapter: text.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2135)


<a id="method-capi_0b33d68b6dea4f41"></a>
## `stbtt_GetGlyphBitmapBoxSubpixel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `glyph` | `int` | Index of the glyph within the font. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | Vertical offset of the glyph or bitmap. † |
| `ix0` | `@int` | Result location for the minimum x coordinate of the glyph bitmap bounds. † |
| `iy0` | `@int` | Result location for the minimum y coordinate of the glyph bitmap bounds. † |
| `ix1` | `@int` | Result location for the maximum x coordinate of the glyph bitmap bounds. † |
| `iy1` | `@int` | Result location for the maximum y coordinate of the glyph bitmap bounds. † |

```c
STBTT_DEF void stbtt_GetGlyphBitmapBoxSubpixel ( const stbtt_fontinfo * font , int glyph , float scale_x , float scale_y , float shift_x , float shift_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Native result:** `void`.

**Call shape [`stbtt_GetGlyphBitmapBoxSubpixel`](../text.lm2#L2111):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(input_font input_glyph input_scale_x input_scale_y input_shift_x input_shift_y input_ix0 input_iy0 input_ix1 input_iy1)
```

**Implementation in header:** [stb_truetype.h:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2834) · [LMX adapter: text.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2095)

Source: [stb_truetype.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-937) · [LMX adapter: text.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2095) · [stb_truetype.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-937) · [LMX adapter: text.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2095)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:937 (stb: stbtt_GetGlyphBitmapBoxSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-937) · [LMX adapter: text.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2095)


<a id="method-capi_0e477a172496d271"></a>
## `stbtt_GetGlyphBitmapSubpixel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | Vertical offset of the glyph or bitmap. † |
| `glyph` | `int` | Index of the glyph within the font. † |
| `width` | `@int` | Result location for the generated glyph image width. † |
| `height` | `@int` | Result location for the generated glyph image height. † |
| `xoff` | `@int` | Horizontal offset of the glyph or bitmap. † |
| `yoff` | `@int` | Vertical offset of the glyph or bitmap. † |

**LMX result type:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetGlyphBitmapSubpixel ( const stbtt_fontinfo * info , float scale_x , float scale_y , float shift_x , float shift_y , int glyph , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Call shape [`stbtt_GetGlyphBitmapSubpixel`](../text.lm2#L1912):**

```lm2
text\font\stb\stbtt_GetGlyphBitmapSubpixel(input_info input_scale_x input_scale_y input_shift_x input_shift_y input_glyph input_width input_height input_xoff input_yoff)
```

**Implementation in header:** [stb_truetype.h:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3828) · [LMX adapter: text.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1895)

Source: [stb_truetype.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-932) · [LMX adapter: text.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1895) · [stb_truetype.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-932) · [LMX adapter: text.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1895)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:932 (stb: stbtt_GetGlyphBitmapSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-932) · [LMX adapter: text.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1895)


<a id="method-capi_92af9fea25f18ebb"></a>
## `stbtt_GetGlyphBox`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `glyph_index` | `int` | Index of the glyph within the font. † |
| `x0` | `@int` | Result location for the minimum x coordinate of the font/glyph bounds. † |
| `y0` | `@int` | Result location for the minimum y coordinate of the font/glyph bounds. † |
| `x1` | `@int` | Result location for the maximum x coordinate of the font/glyph bounds. † |
| `y1` | `@int` | Result location for the maximum y coordinate of the font/glyph bounds. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphBox ( const stbtt_fontinfo * info , int glyph_index , int * x0 , int * y0 , int * x1 , int * y1 )
```

**Native result:** `int`.

**Call shape [`stbtt_GetGlyphBox`](../text.lm2#L2253):**

```lm2
text\font\stb\stbtt_GetGlyphBox(input_info input_glyph_index input_x0 input_y0 input_x1 input_y1)
```

**Implementation in header:** [stb_truetype.h:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1671) · [LMX adapter: text.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2241)

Source: [stb_truetype.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-818) · [LMX adapter: text.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2241) · [stb_truetype.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-818) · [LMX adapter: text.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2241)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:818 (stb: stbtt_GetGlyphBox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-818) · [LMX adapter: text.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2241)


<a id="method-capi_489d9036355a66ef"></a>
## `stbtt_GetGlyphHMetrics`

Gets the bounding box of the visible part of the glyph, in unscaled coordinates

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `glyph_index` | `int` | Index of the glyph within the font. † |
| `advanceWidth` | `@int` | Horizontal advance of the glyph. † |
| `leftSideBearing` | `@int` | Distance from the glyph origin to its left outline boundary. † |

```c
STBTT_DEF void stbtt_GetGlyphHMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceWidth , int * leftSideBearing )
```

**Native result:** `void`.

**Call shape [`stbtt_GetGlyphHMetrics`](../text.lm2#L2219):**

```lm2
text\font\stb\stbtt_GetGlyphHMetrics(input_info input_glyph_index input_advanceWidth input_leftSideBearing)
```

**Implementation in header:** [stb_truetype.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2363) · [LMX adapter: text.lm2:2209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2209)

Source: [stb_truetype.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-813) · [LMX adapter: text.lm2:2209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2209) · [stb_truetype.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-815) · [LMX adapter: text.lm2:2209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:815 (stb: stbtt_GetGlyphHMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-815) · [LMX adapter: text.lm2:2209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2209)


<a id="method-capi_c72f68e197285ca7"></a>
## `stbtt_GetGlyphKernAdvance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `glyph1` | `int` | First glyph index of the kerning pair. † |
| `glyph2` | `int` | Second glyph index of the kerning pair. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphKernAdvance ( const stbtt_fontinfo * info , int glyph1 , int glyph2 )
```

**Native result:** `int`.

**Call shape [`stbtt_GetGlyphKernAdvance`](../text.lm2#L2177):**

```lm2
text\font\stb\stbtt_GetGlyphKernAdvance(input_info input_glyph1 input_glyph2)
```

**Implementation in header:** [stb_truetype.h:2694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2694) · [LMX adapter: text.lm2:2169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2169)

Source: [stb_truetype.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-817) · [LMX adapter: text.lm2:2169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2169) · [stb_truetype.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-817) · [LMX adapter: text.lm2:2169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2169)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:817 (stb: stbtt_GetGlyphKernAdvance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-817) · [LMX adapter: text.lm2:2169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2169)


<a id="method-capi_46c1e3194b691975"></a>
## `stbtt_GetGlyphSDF`

frees the SDF bitmap allocated below

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `scale` | `float` | Scale mapping font coordinates to SDF pixels. † |
| `glyph` | `int` | Index of the glyph within the font. † |
| `padding` | `int` | Extra border around the glyph distance field. † |
| `onedge_value` | `uchar` | Encoded distance-field value corresponding to the glyph outline. † |
| `pixel_dist_scale` | `float` | Change in the encoded SDF value per pixel of signed distance. † |
| `width` | `@int` | Result location for the generated glyph image width. † |
| `height` | `@int` | Result location for the generated glyph image height. † |
| `xoff` | `@int` | Horizontal offset of the glyph or bitmap. † |
| `yoff` | `@int` | Vertical offset of the glyph or bitmap. † |

**LMX result type:** `@uchar`.

```c
STBTT_DEF unsigned char * stbtt_GetGlyphSDF ( const stbtt_fontinfo * info , float scale , int glyph , int padding , unsigned char onedge_value , float pixel_dist_scale , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Call shape [`stbtt_GetGlyphSDF`](../text.lm2#L2001):**

```lm2
text\font\stb\stbtt_GetGlyphSDF(input_info input_scale input_glyph input_padding input_onedge_value input_pixel_dist_scale input_width input_height input_xoff input_yoff)
```

**Implementation in header:** [stb_truetype.h:4692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4692) · [LMX adapter: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1981)

Source: [stb_truetype.h:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-963) · [LMX adapter: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1981) · [stb_truetype.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-965) · [LMX adapter: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1981) · [stb_truetype.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-965) · [LMX adapter: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:965 (stb: stbtt_GetGlyphSDF)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-965) · [LMX adapter: text.lm2:1981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1981)


<a id="method-capi_796693376c813002"></a>
## `stbtt_GetGlyphSVG`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `gl` | `int` | Glyph index whose SVG document is requested. † |
| `svg` | `const: @@char` | Result location for the glyph SVG document data. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphSVG ( const stbtt_fontinfo * info , int gl , const char * * svg )
```

**Native result:** `int`.

**Call shape [`stbtt_GetGlyphSVG`](../text.lm2#L2054):**

```lm2
text\font\stb\stbtt_GetGlyphSVG(input_info input_gl input_svg)
```

**Implementation in header:** [stb_truetype.h:2807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2807) · [LMX adapter: text.lm2:2045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2045)

Source: [stb_truetype.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-879) · [LMX adapter: text.lm2:2045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2045) · [stb_truetype.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-879) · [LMX adapter: text.lm2:2045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2045)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:879 (stb: stbtt_GetGlyphSVG)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-879) · [LMX adapter: text.lm2:2045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2045)


<a id="method-capi_9a81821d53cfb931"></a>
## `stbtt_GetGlyphShape`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `glyph_index` | `int` | Index of the glyph within the font. † |
| `vertices` | `@@stbtt_vertex` | Result location for the glyph-outline vertex array. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetGlyphShape ( const stbtt_fontinfo * info , int glyph_index , stbtt_vertex * * vertices )
```

**Native result:** `int`.

**Call shape [`stbtt_GetGlyphShape`](../text.lm2#L2267):**

```lm2
text\font\stb\stbtt_GetGlyphShape(input_info input_glyph_index input_vertices)
```

**Implementation in header:** [stb_truetype.h:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2355) · [LMX adapter: text.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2258)

Source: [stb_truetype.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-863) · [LMX adapter: text.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2258) · [stb_truetype.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-863) · [LMX adapter: text.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2258)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:863 (stb: stbtt_GetGlyphShape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-863) · [LMX adapter: text.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2258)


<a id="method-capi_461d6ab56b748f98"></a>
## `stbtt_GetGlyphVMetrics`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `glyph_index` | `int` | Index of the glyph within the font. † |
| `advanceHeight` | `@int` | Result location for the vertical glyph advance. † |
| `topSideBearing` | `@int` | Result location for the glyph top-side bearing. † |

```c
STBTT_DEF void stbtt_GetGlyphVMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceHeight , int * topSideBearing )
```

**Native result:** `void`.

**Call shape [`stbtt_GetGlyphVMetrics`](../text.lm2#L2205):**

```lm2
text\font\stb\stbtt_GetGlyphVMetrics(input_info input_glyph_index input_advanceHeight input_topSideBearing)
```

**Implementation in header:** [stb_truetype.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2375) · [LMX adapter: text.lm2:2196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2196)

Source: [stb_truetype.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-816) · [LMX adapter: text.lm2:2196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2196) · [stb_truetype.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-816) · [LMX adapter: text.lm2:2196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2196)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:816 (stb: stbtt_GetGlyphVMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-816) · [LMX adapter: text.lm2:2196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2196)


<a id="method-capi_005b33f77b8b2ad4"></a>
## `stbtt_GetKerningTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `table` | `@stbtt_kerningentry` | Destination array receiving font kerning-pair records. † |
| `table_length` | `int` | Length or extent of the data referenced by `table`. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetKerningTable ( const stbtt_fontinfo * info , stbtt_kerningentry * table , int table_length )
```

**Native result:** `int`.

**Call shape [`stbtt_GetKerningTable`](../text.lm2#L2404):**

```lm2
text\font\stb\stbtt_GetKerningTable(input_info input_table input_table_length)
```

**Implementation in header:** [stb_truetype.h:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2396) · [LMX adapter: text.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2395)

Source: [stb_truetype.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-829) · [LMX adapter: text.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2395) · [stb_truetype.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-829) · [LMX adapter: text.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:829 (stb: stbtt_GetKerningTable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-829) · [LMX adapter: text.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2395)


<a id="method-capi_188da48024c3241a"></a>
## `stbtt_GetKerningTableLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetKerningTableLength ( const stbtt_fontinfo * info )
```

**Native result:** `int`.

**Call shape [`stbtt_GetKerningTableLength`](../text.lm2#L2779):**

```lm2
text\font\stb\stbtt_GetKerningTableLength(input_info)
```

<a id="worked-capi_188da48024c3241a"></a>
**LMX example · `stbtt_GetKerningTableLength`**

Compare the result of `stbtt_GetKerningTableLength` with a threshold of 16, including the boundary.

```lm2
int:
    measured := text\font\stb\stbtt_GetKerningTableLength(info)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [stb_truetype.h:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2381) · [LMX adapter: text.lm2:2774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2774)

Source: [stb_truetype.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-828) · [LMX adapter: text.lm2:2774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2774)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:828 (stb: stbtt_GetKerningTableLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-828) · [LMX adapter: text.lm2:2774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2774)


<a id="method-capi_2b0769f198608214"></a>
## `stbtt_GetNumberOfFonts`

///////////////////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uchar` | Bytes of the TrueType/OpenType font or font collection. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_GetNumberOfFonts ( const unsigned char * data )
```

**Native result:** `int`.

**Call shape [`stbtt_GetNumberOfFonts`](../text.lm2#L1722):**

```lm2
text\font\stb\stbtt_GetNumberOfFonts(input_data)
```

<a id="worked-capi_2b0769f198608214"></a>
**LMX example · `stbtt_GetNumberOfFonts`**

Compare the result of `stbtt_GetNumberOfFonts` with a threshold of 16, including the boundary.

```lm2
int: measured := text\font\stb\stbtt_GetNumberOfFonts(data), atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

FONT LOADING

</details>

**Implementation in header:** [stb_truetype.h:5191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5191) · [LMX adapter: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1716)

Source: [stb_truetype.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-695) · [LMX adapter: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1716) · [stb_truetype.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-701) · [LMX adapter: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1716) · [stb_truetype.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-701) · [LMX adapter: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1716)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:701 (stb: stbtt_GetNumberOfFonts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-701) · [LMX adapter: text.lm2:1716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1716)


<a id="method-capi_08a4515e10f25499"></a>
## `stbtt_GetPackedQuad`

If skip != 0, this tells stb_truetype to skip any codepoints for which there is no corresponding glyph. If skip=0, which is the default, then codepoints without a glyph received the font's "missing character" glyph, typically an empty box by convention.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chardata` | `const: @stbtt_packedchar` | Glyph metrics and atlas-placement records for the baked or packed characters. † |
| `pw` | `int` | Width of the glyph-atlas bitmap. † |
| `ph` | `int` | same data as above |
| `char_index` | `int` | character to display |
| `xpos` | `@float` | Current text-pen x position, updated by the glyph advance. † |
| `ypos` | `@float` | pointers to current position in screen pixel space |
| `q` | `@stbtt_aligned_quad` | output: quad to draw |
| `align_to_integer` | `int` | Whether the glyph quad is aligned to integer pixel coordinates. † |

```c
STBTT_DEF void stbtt_GetPackedQuad ( const stbtt_packedchar * chardata , int pw , int ph , int char_index , float * xpos , float * ypos , stbtt_aligned_quad * q , int align_to_integer )
```

**Native result:** `void`.

**Call shape [`stbtt_GetPackedQuad`](../text.lm2#L2582):**

```lm2
text\font\stb\stbtt_GetPackedQuad(input_chardata input_pw input_ph input_char_index input_xpos input_ypos input_q input_align_to_integer)
```

**Implementation in header:** [stb_truetype.h:4480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4480) · [LMX adapter: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2563)

Source: [stb_truetype.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-656) · [LMX adapter: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2563) · [stb_truetype.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-661) · [LMX adapter: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2563) · [stb_truetype.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-661) · [LMX adapter: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2563) · [stb_truetype.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-662) · [LMX adapter: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2563) · [stb_truetype.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-664) · [LMX adapter: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2563) · [stb_truetype.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-663) · [LMX adapter: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2563)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:661 (stb: stbtt_GetPackedQuad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-661) · [LMX adapter: text.lm2:2563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2563)


<a id="method-capi_e8233bff2977512d"></a>
## `stbtt_GetScaledFontVMetrics`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fontdata` | `const: @uchar` | Bytes of the TrueType/OpenType font or font collection. † |
| `index` | `int` | Font index within the input font collection. † |
| `size` | `float` | Requested font size used to scale the vertical metrics. † |
| `ascent` | `@float` | Font ascent metric. † |
| `descent` | `@float` | Font descent metric. † |
| `lineGap` | `@float` | Additional line-spacing metric of the font. † |

```c
STBTT_DEF void stbtt_GetScaledFontVMetrics ( const unsigned char * fontdata , int index , float size , float * ascent , float * descent , float * lineGap )
```

**Native result:** `void`.

**Call shape [`stbtt_GetScaledFontVMetrics`](../text.lm2#L1789):**

```lm2
text\font\stb\stbtt_GetScaledFontVMetrics(input_fontdata input_index input_size input_ascent input_descent input_lineGap)
```

**Implementation in header:** [stb_truetype.h:4467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4467) · [LMX adapter: text.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1777)

Source: [stb_truetype.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-568) · [LMX adapter: text.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1777) · [stb_truetype.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-568) · [LMX adapter: text.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1777)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:568 (stb: stbtt_GetScaledFontVMetrics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-568) · [LMX adapter: text.lm2:1777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1777)


<a id="method-capi_064eb1312e950004"></a>
## `stbtt_InitFont`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `data` | `const: @uchar` | Bytes of the TrueType/OpenType font or font collection. † |
| `offset` | `int` | Byte offset of the selected font within the font data. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_InitFont ( stbtt_fontinfo * info , const unsigned char * data , int offset )
```

**Native result:** `int`.

**Call shape [`stbtt_InitFont`](../text.lm2#L2623):**

```lm2
text\font\stb\stbtt_InitFont(input_info input_data input_offset)
```

**Implementation in header:** [stb_truetype.h:5196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-5196) · [LMX adapter: text.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2614)

Source: [stb_truetype.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-737) · [LMX adapter: text.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2614) · [stb_truetype.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-737) · [LMX adapter: text.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2614)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:737 (stb: stbtt_InitFont)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-737) · [LMX adapter: text.lm2:2614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2614)


<a id="method-capi_734526c0ee35157a"></a>
## `stbtt_IsGlyphEmpty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `glyph_index` | `int` | Index of the glyph within the font. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_IsGlyphEmpty ( const stbtt_fontinfo * info , int glyph_index )
```

**Native result:** `int`.

**Call shape [`stbtt_IsGlyphEmpty`](../text.lm2#L2025):**

```lm2
text\font\stb\stbtt_IsGlyphEmpty(input_info input_glyph_index)
```

**Implementation in header:** [stb_truetype.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-1692) · [LMX adapter: text.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2018)

Source: [stb_truetype.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-859) · [LMX adapter: text.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2018)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:859 (stb: stbtt_IsGlyphEmpty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-859) · [LMX adapter: text.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2018)


<a id="method-capi_63faa20bd83e533c"></a>
## `stbtt_MakeCodepointBitmap`

the same as stbtt_GetCodepointBitmap, but you can specify a subpixel shift for the character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `output` | `@uchar` | Destination glyph-coverage bitmap. † |
| `out_w` | `int` | Width of the destination glyph bitmap. † |
| `out_h` | `int` | Height of the destination glyph bitmap. † |
| `out_stride` | `int` | Distance in bytes between rows of the destination glyph bitmap. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |

```c
STBTT_DEF void stbtt_MakeCodepointBitmap ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , int codepoint )
```

**Native result:** `void`.

**Call shape [`stbtt_MakeCodepointBitmap`](../text.lm2#L2539):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_codepoint)
```

**Implementation in header:** [stb_truetype.h:3917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3917) · [LMX adapter: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2523)

Source: [stb_truetype.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-901) · [LMX adapter: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2523) · [stb_truetype.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-904) · [LMX adapter: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2523) · [stb_truetype.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-904) · [LMX adapter: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2523)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:904 (stb: stbtt_MakeCodepointBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-904) · [LMX adapter: text.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2523)


<a id="method-capi_680ed38b98edbeed"></a>
## `stbtt_MakeCodepointBitmapSubpixel`

the same as stbtt_GetCodepointBitmap, but you pass in storage for the bitmap in the form of 'output', with row spacing of 'out_stride' bytes. the bitmap is clipped to out_w/out_h bytes. Call stbtt_GetCodepointBitmapBox to get the width and height and positioning info for it first.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `output` | `@uchar` | Storage for the result produced by the operation. † |
| `out_w` | `int` | Width of the destination glyph bitmap. † |
| `out_h` | `int` | Height of the destination glyph bitmap. † |
| `out_stride` | `int` | Distance in bytes between rows of the destination glyph bitmap. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | Vertical offset of the glyph or bitmap. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |

```c
STBTT_DEF void stbtt_MakeCodepointBitmapSubpixel ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int codepoint )
```

**Native result:** `void`.

**Call shape [`stbtt_MakeCodepointBitmapSubpixel`](../text.lm2#L2497):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_codepoint)
```

**Implementation in header:** [stb_truetype.h:3907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3907) · [LMX adapter: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2477)

Source: [stb_truetype.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-905) · [LMX adapter: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2477) · [stb_truetype.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-910) · [LMX adapter: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2477) · [stb_truetype.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-910) · [LMX adapter: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2477)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:910 (stb: stbtt_MakeCodepointBitmapSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-910) · [LMX adapter: text.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2477)


<a id="method-capi_a0a81f19afa31936"></a>
## `stbtt_MakeCodepointBitmapSubpixelPrefilter`

same as stbtt_MakeCodepointBitmap, but you can specify a subpixel shift for the character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `output` | `@uchar` | Storage for the result produced by the operation. † |
| `out_w` | `int` | Width of the destination glyph bitmap. † |
| `out_h` | `int` | Height of the destination glyph bitmap. † |
| `out_stride` | `int` | Distance in bytes between rows of the destination glyph bitmap. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | Vertical offset of the glyph or bitmap. † |
| `oversample_x` | `int` | Horizontal oversampling factor used for glyph rasterization. † |
| `oversample_y` | `int` | Vertical oversampling factor used for glyph rasterization. † |
| `sub_x` | `@float` | Result location for the horizontal subpixel shift produced by prefiltering. † |
| `sub_y` | `@float` | Result location for the vertical subpixel shift produced by prefiltering. † |
| `codepoint` | `int` | Unicode code point whose glyph is accessed. † |

```c
STBTT_DEF void stbtt_MakeCodepointBitmapSubpixelPrefilter ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int oversample_x , int oversample_y , float * sub_x , float * sub_y , int codepoint )
```

**Native result:** `void`.

**Call shape [`stbtt_MakeCodepointBitmapSubpixelPrefilter`](../text.lm2#L2472):**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_codepoint)
```

**Implementation in header:** [stb_truetype.h:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3902) · [LMX adapter: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2448)

Source: [stb_truetype.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-911) · [LMX adapter: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2448) · [stb_truetype.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-914) · [LMX adapter: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2448) · [stb_truetype.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-914) · [LMX adapter: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2448)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:914 (stb: stbtt_MakeCodepointBitmapSubpixelPrefilter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-914) · [LMX adapter: text.lm2:2448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2448)


<a id="method-capi_031a6f26cb84b557"></a>
## `stbtt_MakeGlyphBitmap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `output` | `@uchar` | Destination glyph-coverage bitmap. † |
| `out_w` | `int` | Width of the destination glyph bitmap. † |
| `out_h` | `int` | Height of the destination glyph bitmap. † |
| `out_stride` | `int` | Distance in bytes between rows of the destination glyph bitmap. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `glyph` | `int` | Index of the glyph within the font. † |

```c
STBTT_DEF void stbtt_MakeGlyphBitmap ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , int glyph )
```

**Native result:** `void`.

**Call shape [`stbtt_MakeGlyphBitmap`](../text.lm2#L2558):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmap(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_glyph)
```

**Implementation in header:** [stb_truetype.h:3892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3892) · [LMX adapter: text.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2543)

Source: [stb_truetype.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-933) · [LMX adapter: text.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2543) · [stb_truetype.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-933) · [LMX adapter: text.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2543)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:933 (stb: stbtt_MakeGlyphBitmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-933) · [LMX adapter: text.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2543)


<a id="method-capi_a52be9f9ed95f5f4"></a>
## `stbtt_MakeGlyphBitmapSubpixel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `output` | `@uchar` | Storage for the result produced by the operation. † |
| `out_w` | `int` | Width of the destination glyph bitmap. † |
| `out_h` | `int` | Height of the destination glyph bitmap. † |
| `out_stride` | `int` | Distance in bytes between rows of the destination glyph bitmap. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | Vertical offset of the glyph or bitmap. † |
| `glyph` | `int` | Index of the glyph within the font. † |

```c
STBTT_DEF void stbtt_MakeGlyphBitmapSubpixel ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int glyph )
```

**Native result:** `void`.

**Call shape [`stbtt_MakeGlyphBitmapSubpixel`](../text.lm2#L2518):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixel(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_glyph)
```

**Implementation in header:** [stb_truetype.h:3873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3873) · [LMX adapter: text.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2501)

Source: [stb_truetype.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-934) · [LMX adapter: text.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2501) · [stb_truetype.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-934) · [LMX adapter: text.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2501)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:934 (stb: stbtt_MakeGlyphBitmapSubpixel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-934) · [LMX adapter: text.lm2:2501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2501)


<a id="method-capi_c082555542385f1f"></a>
## `stbtt_MakeGlyphBitmapSubpixelPrefilter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `output` | `@uchar` | Storage for the result produced by the operation. † |
| `out_w` | `int` | Width of the destination glyph bitmap. † |
| `out_h` | `int` | Height of the destination glyph bitmap. † |
| `out_stride` | `int` | Distance in bytes between rows of the destination glyph bitmap. † |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | Vertical scale applied to the glyph geometry. † |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | Vertical offset of the glyph or bitmap. † |
| `oversample_x` | `int` | Horizontal oversampling factor used for glyph rasterization. † |
| `oversample_y` | `int` | Vertical oversampling factor used for glyph rasterization. † |
| `sub_x` | `@float` | Result location for the horizontal subpixel shift produced by prefiltering. † |
| `sub_y` | `@float` | Result location for the vertical subpixel shift produced by prefiltering. † |
| `glyph` | `int` | Index of the glyph within the font. † |

```c
STBTT_DEF void stbtt_MakeGlyphBitmapSubpixelPrefilter ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int oversample_x , int oversample_y , float * sub_x , float * sub_y , int glyph )
```

**Native result:** `void`.

**Call shape [`stbtt_MakeGlyphBitmapSubpixelPrefilter`](../text.lm2#L2444):**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(input_info input_output input_out_w input_out_h input_out_stride input_scale_x input_scale_y input_shift_x input_shift_y input_oversample_x input_oversample_y input_sub_x input_sub_y input_glyph)
```

**Implementation in header:** [stb_truetype.h:4299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4299) · [LMX adapter: text.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2421)

Source: [stb_truetype.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-935) · [LMX adapter: text.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2421) · [stb_truetype.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-935) · [LMX adapter: text.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:935 (stb: stbtt_MakeGlyphBitmapSubpixelPrefilter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-935) · [LMX adapter: text.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2421)


<a id="method-capi_fe01a7618666fb74"></a>
## `stbtt_PackBegin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |
| `pixels` | `@uchar` | Destination grayscale bitmap used for the font atlas. † |
| `width` | `int` | Font-atlas width in pixels. † |
| `height` | `int` | Font-atlas height in pixels. † |
| `stride_in_bytes` | `int` | Byte distance between adjacent rows of the font atlas. † |
| `padding` | `int` | Padding inserted between packed glyph rectangles. † |
| `alloc_context` | `@` | User allocation context passed to the font-packing allocator. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_PackBegin ( stbtt_pack_context * spc , unsigned char * pixels , int width , int height , int stride_in_bytes , int padding , void * alloc_context )
```

**Native result:** `int`.

**Call shape [`stbtt_PackBegin`](../text.lm2#L2736):**

```lm2
text\font\stb\stbtt_PackBegin(input_spc input_pixels input_width input_height input_stride_in_bytes input_padding input_alloc_context)
```

**Implementation in header:** [stb_truetype.h:4072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4072) · [LMX adapter: text.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722)

Source: [stb_truetype.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-592) · [LMX adapter: text.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722) · [stb_truetype.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-592) · [LMX adapter: text.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:592 (stb: stbtt_PackBegin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-592) · [LMX adapter: text.lm2:2722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2722)


<a id="method-capi_f5a045ed7289a027"></a>
## `stbtt_PackEnd`

Initializes a packing context stored in the passed-in stbtt_pack_context. Future calls using this context will pack characters into the bitmap passed in here: a 1-channel bitmap that is width * height. stride_in_bytes is the distance from one row to the next (or 0 to mean they are packed tightly together). "padding" is the amount of padding to leave between each character (normally you want '1' for bitmaps you'll use as textures with bilinear filtering).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |

```c
STBTT_DEF void stbtt_PackEnd ( stbtt_pack_context * spc )
```

**Native result:** `void`.

**Call shape [`stbtt_PackEnd`](../text.lm2#L2792):**

```lm2
text\font\stb\stbtt_PackEnd(input_spc)
```

<a id="worked-capi_f5a045ed7289a027"></a>
**LMX example · `stbtt_PackEnd`**

Count calls to `stbtt_PackEnd` while processing the next item.

```lm2
if: hasItem
    text\font\stb\stbtt_PackEnd(spc)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

<details>
<summary>Details from the library documentation</summary>

Returns 0 on failure, 1 on success.

</details>

**Implementation in header:** [stb_truetype.h:4104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4104) · [LMX adapter: text.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)

Source: [stb_truetype.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-593) · [LMX adapter: text.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784) · [stb_truetype.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-603) · [LMX adapter: text.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:603 (stb: stbtt_PackEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-603) · [LMX adapter: text.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2784)


<a id="method-capi_c040ced8deb7e132"></a>
## `stbtt_PackFontRange`

Cleans up the packing context and frees all memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |
| `fontdata` | `const: @uchar` | Bytes of the TrueType/OpenType font or font collection. † |
| `font_index` | `int` | Index selecting a font within the font collection. † |
| `font_size` | `float` | Requested font size interpreted by the font-packing API. † |
| `first_unicode_char_in_range` | `int` | Unicode code point of the first character in the range. † |
| `num_chars_in_range` | `int` | Number of Unicode characters in the range to pack. † |
| `chardata_for_range` | `@stbtt_packedchar` | Glyph metrics and atlas-placement records for the baked or packed characters. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_PackFontRange ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , float font_size , int first_unicode_char_in_range , int num_chars_in_range , stbtt_packedchar * chardata_for_range )
```

**Native result:** `int`.

**Call shape [`stbtt_PackFontRange`](../text.lm2#L2646):**

```lm2
text\font\stb\stbtt_PackFontRange(input_spc input_fontdata input_font_index input_font_size input_first_unicode_char_in_range input_num_chars_in_range input_chardata_for_range)
```

**Implementation in header:** [stb_truetype.h:4455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4455) · [LMX adapter: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2628)

Source: [stb_truetype.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-604) · [LMX adapter: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2628) · [stb_truetype.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-608) · [LMX adapter: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2628) · [stb_truetype.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-608) · [LMX adapter: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2628)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:608 (stb: stbtt_PackFontRange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-608) · [LMX adapter: text.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2628)


<a id="method-capi_953f8a6f064acbd9"></a>
## `stbtt_PackFontRanges`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |
| `fontdata` | `const: @uchar` | Bytes of the TrueType/OpenType font or font collection. † |
| `font_index` | `int` | Index selecting a font within the font collection. † |
| `ranges` | `@stbtt_pack_range` | Character ranges and per-range font-packing settings. † |
| `num_ranges` | `int` | Number of entries in `ranges`. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_PackFontRanges ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , stbtt_pack_range * ranges , int num_ranges )
```

**Native result:** `int`.

**Call shape [`stbtt_PackFontRanges`](../text.lm2#L2664):**

```lm2
text\font\stb\stbtt_PackFontRanges(input_spc input_fontdata input_font_index input_ranges input_num_ranges)
```

**Implementation in header:** [stb_truetype.h:4419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4419) · [LMX adapter: text.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2651)

Source: [stb_truetype.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-633) · [LMX adapter: text.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2651) · [stb_truetype.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-633) · [LMX adapter: text.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2651)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:633 (stb: stbtt_PackFontRanges)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-633) · [LMX adapter: text.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2651)


<a id="method-capi_f1aabfbcccd96c88"></a>
## `stbtt_PackFontRangesGatherRects`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `ranges` | `@stbtt_pack_range` | Character ranges and per-range font-packing settings. † |
| `num_ranges` | `int` | Number of entries in `ranges`. † |
| `rects` | `@stbrp_rect` | Glyph rectangles used by the font-atlas packing operation. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_PackFontRangesGatherRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Native result:** `int`.

**Call shape [`stbtt_PackFontRangesGatherRects`](../text.lm2#L2695):**

```lm2
text\font\stb\stbtt_PackFontRangesGatherRects(input_spc input_info input_ranges input_num_ranges input_rects)
```

**Implementation in header:** [stb_truetype.h:4264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4264) · [LMX adapter: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2682)

Source: [stb_truetype.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-667) · [LMX adapter: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2682) · [stb_truetype.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-667) · [LMX adapter: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2682)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:667 (stb: stbtt_PackFontRangesGatherRects)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-667) · [LMX adapter: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2682)


<a id="method-capi_8280e185506b6a15"></a>
## `stbtt_PackFontRangesPackRects`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |
| `rects` | `@stbrp_rect` | Glyph rectangles used by the font-atlas packing operation. † |
| `num_rects` | `int` | Number of entries in `rects`. † |

```c
STBTT_DEF void stbtt_PackFontRangesPackRects ( stbtt_pack_context * spc , stbrp_rect * rects , int num_rects )
```

**Native result:** `void`.

**Call shape [`stbtt_PackFontRangesPackRects`](../text.lm2#L2717):**

```lm2
text\font\stb\stbtt_PackFontRangesPackRects(input_spc input_rects input_num_rects)
```

**Implementation in header:** [stb_truetype.h:4414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4414) · [LMX adapter: text.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2709)

Source: [stb_truetype.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-668) · [LMX adapter: text.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2709) · [stb_truetype.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-668) · [LMX adapter: text.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2709)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:668 (stb: stbtt_PackFontRangesPackRects)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-668) · [LMX adapter: text.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2709)


<a id="method-capi_e594ce634eeed8a3"></a>
## `stbtt_PackFontRangesRenderIntoRects`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `ranges` | `@stbtt_pack_range` | Character ranges and per-range font-packing settings. † |
| `num_ranges` | `int` | Number of entries in `ranges`. † |
| `rects` | `@stbrp_rect` | Glyph rectangles used by the font-atlas packing operation. † |

**LMX result type:** `int`.

```c
STBTT_DEF int stbtt_PackFontRangesRenderIntoRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Native result:** `int`.

**Call shape [`stbtt_PackFontRangesRenderIntoRects`](../text.lm2#L2704):**

```lm2
text\font\stb\stbtt_PackFontRangesRenderIntoRects(input_spc input_info input_ranges input_num_ranges input_rects)
```

**Implementation in header:** [stb_truetype.h:4323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4323) · [LMX adapter: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2682)

Source: [stb_truetype.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-669) · [LMX adapter: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2682) · [stb_truetype.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-669) · [LMX adapter: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2682)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:669 (stb: stbtt_PackFontRangesRenderIntoRects)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-669) · [LMX adapter: text.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2682)


<a id="method-capi_cf3483946d7657a4"></a>
## `stbtt_PackSetOversampling`

Creates character bitmaps from multiple ranges of characters stored in ranges. This will usually create a better-packed bitmap than multiple calls to stbtt_PackFontRange. Note that you can call this multiple times within a single PackBegin/PackEnd.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |
| `h_oversample` | `uint` | Horizontal oversampling factor used for glyph rasterization. † |
| `v_oversample` | `uint` | Vertical oversampling factor used for glyph rasterization. † |

```c
STBTT_DEF void stbtt_PackSetOversampling ( stbtt_pack_context * spc , unsigned int h_oversample , unsigned int v_oversample )
```

**Native result:** `void`.

**Call shape [`stbtt_PackSetOversampling`](../text.lm2#L2751):**

```lm2
text\font\stb\stbtt_PackSetOversampling(input_spc input_h_oversample input_v_oversample)
```

**Implementation in header:** [stb_truetype.h:4110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4110) · [LMX adapter: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2741)

Source: [stb_truetype.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-634) · [LMX adapter: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2741) · [stb_truetype.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-639) · [LMX adapter: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2741) · [stb_truetype.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-639) · [LMX adapter: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2741)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:639 (stb: stbtt_PackSetOversampling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-639) · [LMX adapter: text.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2741)


<a id="method-capi_ee76426260126798"></a>
## `stbtt_PackSetSkipMissingCodepoints`

Oversampling a font increases the quality by allowing higher-quality subpixel positioning, and is especially valuable at smaller text sizes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spc` | `@stbtt_pack_context` | Glyph-atlas packing context. † |
| `skip` | `int` | Whether missing code points are skipped during font packing. † |

```c
STBTT_DEF void stbtt_PackSetSkipMissingCodepoints ( stbtt_pack_context * spc , int skip )
```

**Native result:** `void`.

**Call shape [`stbtt_PackSetSkipMissingCodepoints`](../text.lm2#L2677):**

```lm2
text\font\stb\stbtt_PackSetSkipMissingCodepoints(input_spc input_skip)
```

<details>
<summary>Details from the library documentation</summary>

This function sets the amount of oversampling for all following calls to
stbtt_PackFontRange(s) or stbtt_PackFontRangesGatherRects for a given
pack context. The default (no oversampling) is achieved by h_oversample=1
and v_oversample=1. The total number of pixels required is
h_oversample*v_oversample larger than the default; for example, 2x2
oversampling requires 4x the storage of 1x1. For best results, render
oversampled textures with bilinear filtering. Look at the readme in
stb/tests/oversample for information about oversampled fonts

To use with PackFontRangesGather etc., you must set it before calls
call to PackFontRangesGatherRects.

</details>

**Implementation in header:** [stb_truetype.h:4120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-4120) · [LMX adapter: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2669)

Source: [stb_truetype.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-640) · [LMX adapter: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2669) · [stb_truetype.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-655) · [LMX adapter: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2669) · [stb_truetype.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-655) · [LMX adapter: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2669)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:655 (stb: stbtt_PackSetSkipMissingCodepoints)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-655) · [LMX adapter: text.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2669)


<a id="method-capi_fb7dd1bb3b3e8b53"></a>
## `stbtt_Rasterize`

rasterize a shape with quadratic beziers into a bitmap

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@stbtt__bitmap` | 1-channel bitmap to draw into |
| `flatness_in_pixels` | `float` | allowable error of curve in pixels |
| `vertices` | `@stbtt_vertex` | array of vertices defining shape |
| `num_verts` | `int` | number of vertices in above array |
| `scale_x` | `float` | Horizontal scale applied to the glyph geometry. † |
| `scale_y` | `float` | scale applied to input vertices |
| `shift_x` | `float` | Horizontal offset of the glyph or bitmap. † |
| `shift_y` | `float` | translation applied to input vertices |
| `x_off` | `int` | Horizontal offset applied to rasterized glyph coordinates. † |
| `y_off` | `int` | another translation applied to input |
| `invert` | `int` | if non-zero, vertically flip shape |
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

```c
STBTT_DEF void stbtt_Rasterize ( stbtt__bitmap * result , float flatness_in_pixels , stbtt_vertex * vertices , int num_verts , float scale_x , float scale_y , float shift_x , float shift_y , int x_off , int y_off , int invert , void * userdata )
```

**Native result:** `void`.

**Call shape [`stbtt_Rasterize`](../text.lm2#L2609):**

```lm2
text\font\stb\stbtt_Rasterize(input_result input_flatness_in_pixels input_vertices input_num_verts input_scale_x input_scale_y input_shift_x input_shift_y input_x_off input_y_off input_invert input_userdata)
```

**Implementation in header:** [stb_truetype.h:3810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-3810) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587)

Source: [stb_truetype.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-947) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-948) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-949) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-955) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-951) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-948) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-952) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-953) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-950) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587) · [stb_truetype.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-954) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:948 (stb: stbtt_Rasterize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-948) · [LMX adapter: text.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-2587)


<a id="method-capi_24bd89dac92d4325"></a>
## `stbtt_ScaleForMappingEmToPixels`

computes a scale factor to produce a font whose width is 'pixels' wide. Width is measured as the distance from the left-side-bearing to the right-side-bearing

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `pixels` | `float` | Size of the font em square in pixels. † |

**LMX result type:** `float`.

```c
STBTT_DEF float stbtt_ScaleForMappingEmToPixels ( const stbtt_fontinfo * info , float pixels )
```

**Native result:** `float`.

**Call shape [`stbtt_ScaleForMappingEmToPixels`](../text.lm2#L1847):**

```lm2
text\font\stb\stbtt_ScaleForMappingEmToPixels(input_info input_pixels)
```

**Implementation in header:** [stb_truetype.h:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2779) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)

Source: [stb_truetype.h:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-771) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838) · [stb_truetype.h:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-774) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838) · [stb_truetype.h:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-774) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:774 (stb: stbtt_ScaleForMappingEmToPixels)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-774) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)


<a id="method-capi_949ec7b55761d7bc"></a>
## `stbtt_ScaleForPixelHeight`

If you're going to perform multiple operations on the same character and you want a speed-up, call this function with the character you're going to process, then use glyph-based functions instead of the codepoint-based functions. Returns 0 if the character codepoint is not defined in the font.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `pixels` | `float` | Requested font height in pixels. † |

**LMX result type:** `float`.

```c
STBTT_DEF float stbtt_ScaleForPixelHeight ( const stbtt_fontinfo * info , float pixels )
```

**Native result:** `float`.

**Call shape [`stbtt_ScaleForPixelHeight`](../text.lm2#L1856):**

```lm2
text\font\stb\stbtt_ScaleForPixelHeight(input_info input_pixels)
```

<details>
<summary>Details from the library documentation</summary>

///////////////////////////////////////////////////////////////////////////

CHARACTER PROPERTIES

</details>

**Implementation in header:** [stb_truetype.h:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2767) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)

Source: [stb_truetype.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-750) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838) · [stb_truetype.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-762) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838) · [stb_truetype.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-762) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:762 (stb: stbtt_ScaleForPixelHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-762) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)


<a id="method-capi_424663d9156b1df2"></a>
## `stbtt_ScaleForPixelWidth`

computes a scale factor to produce a font whose "height" is 'pixels' tall. Height is measured as the distance from the highest ascender to the lowest descender; in other words, it's equivalent to calling stbtt_GetFontVMetrics and computing: scale = pixels / (ascent - descent) so if you prefer to measure height by the ascent only, use a similar calculation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @stbtt_fontinfo` | TrueType/OpenType font descriptor used to access glyphs and font metrics. † |
| `pixels` | `float` | Requested font width in pixels. † |

**LMX result type:** `float`.

```c
STBTT_DEF float stbtt_ScaleForPixelWidth ( const stbtt_fontinfo * info , float pixels )
```

**Native result:** `float`.

**Call shape [`stbtt_ScaleForPixelWidth`](../text.lm2#L1866):**

```lm2
text\font\stb\stbtt_ScaleForPixelWidth(input_info input_pixels)
```

**Implementation in header:** [stb_truetype.h:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-2773) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)

Source: [stb_truetype.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-763) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838) · [stb_truetype.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-770) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838) · [stb_truetype.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-770) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: TrueType](https://en.wikipedia.org/wiki/TrueType) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [C source: stb_truetype.h:770 (stb: stbtt_ScaleForPixelWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=en#line-770) · [LMX adapter: text.lm2:1838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1838)


<a id="method-capi_cb83e165e06122e7"></a>
## `stbvox_get_bounds`

Sets the global coordinates for this chunk, such that (0,0,0) relative coordinates will be at (x,y,z) in global coordinates.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `bounds` | `@[][3]float` | Result array receiving the voxel mesh bounding box. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_get_bounds ( stbvox_mesh_maker * mm , float bounds [ 2 ] [ 3 ] )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_get_bounds`](../image.lm2#L77808):**

```lm2
image\stb\stbvox_get_bounds(input_mm input_bounds)
```

<a id="worked-capi_cb83e165e06122e7"></a>
**LMX example · `stbvox_get_bounds`**

Count calls to `stbvox_get_bounds` while processing the next item.

```lm2
if: hasItem
    image\stb\stbvox_get_bounds(mm bounds)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [stb_voxel_render.h:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3619) · [LMX adapter: image.lm2:77799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77799)

Source: [stb_voxel_render.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-481) · [LMX adapter: image.lm2:77799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77799) · [stb_voxel_render.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-484) · [LMX adapter: image.lm2:77799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77799) · [stb_voxel_render.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-484) · [LMX adapter: image.lm2:77799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77799)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_c23a3aa620f90f15"></a>
## `stbvox_get_buffer_count`

Call this to set the buffer into which stbvox will write the mesh it creates. It can build more than one mesh in parallel (distinguished by the 'mesh' parameter), and each mesh can be made up of more than one buffer (distinguished by the 'slot' parameter).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |

**LMX result type:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_buffer_count ( stbvox_mesh_maker * mm )
```

**Native result:** `STBVXDEC int`.

**Call shape [`stbvox_get_buffer_count`](../image.lm2#L78231):**

```lm2
image\stb\stbvox_get_buffer_count(input_mm)
```

<details>
<summary>Details from the library documentation</summary>

Multiple meshes are under your control; use the 'selector' input
variable to choose which mesh each voxel's vertices are written to.
For example, you can use this to generate separate meshes for opaque
and transparent data.

You can query the number of slots by calling stbvox_get_buffer_count
described below. The meaning of the buffer for each slot depends
on STBVOX_CONFIG_MODE.

In mode 0 & mode 20, there is only one slot. The mesh data for that
slot is two interleaved vertex attributes: attr_vertex, a single
32-bit uint, and attr_face, a single 32-bit uint.

In mode 1 & mode 21, there are two slots. The first buffer should
be four times as large as the second buffer. The first buffer
contains a single vertex attribute: 'attr_vertex', a single 32-bit uint.
The second buffer contains texture buffer data (an array of 32-bit uints)
that will be accessed through the sampler identified by STBVOX_UNIFORM_face_data.

</details>

**Implementation in header:** [stb_voxel_render.h:3532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3532) · [LMX adapter: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78223)

Source: [stb_voxel_render.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-364) · [LMX adapter: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78223) · [stb_voxel_render.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-388) · [LMX adapter: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78223)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_cad5b81aac518059"></a>
## `stbvox_get_buffer_size_per_quad`

Returns the number of buffers needed per mesh as described above.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `slot` | `int` | Vertex-buffer slot within the selected mesh. † |

**LMX result type:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_buffer_size_per_quad ( stbvox_mesh_maker * mm , int slot )
```

**Native result:** `STBVXDEC int`.

**Call shape [`stbvox_get_buffer_size_per_quad`](../image.lm2#L77866):**

```lm2
image\stb\stbvox_get_buffer_size_per_quad(input_mm input_slot)
```

<a id="worked-capi_cad5b81aac518059"></a>
**LMX example · `stbvox_get_buffer_size_per_quad`**

Collect the inputs of `stbvox_get_buffer_size_per_quad` in one method description.

```lm2
ReadStbvoxGetBufferSizePerQuad:
    @image\stb\stbvox_mesh_maker: mm
    int: slot
    return: image\stb\STBVXDEC_int
    run:
        return: image\stb\stbvox_get_buffer_size_per_quad(mm slot)
```

Calling `run` yields a `STBVXDEC_int` value that another method of the same input type can receive.

**Implementation in header:** [stb_voxel_render.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3538) · [LMX adapter: image.lm2:77858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77858)

Source: [stb_voxel_render.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-389) · [LMX adapter: image.lm2:77858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77858) · [stb_voxel_render.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-391) · [LMX adapter: image.lm2:77858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77858) · [stb_voxel_render.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-391) · [LMX adapter: image.lm2:77858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77858)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_9323da8a4d91dc5f"></a>
## `stbvox_get_fragment_shader`

Returns the (currently GLSL-only) vertex shader.

### Arguments

No arguments.

**LMX result type:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_fragment_shader ( void )
```

**Native result:** `STBVXDEC char *`.

**Call shape [`stbvox_get_fragment_shader`](../image.lm2#L78043):**

```lm2
image\stb\stbvox_get_fragment_shader()
```

**Implementation in header:** [stb_voxel_render.h:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-1976) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037)

Source: [stb_voxel_render.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-517) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037) · [stb_voxel_render.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-519) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_6e1739c7604a1c10"></a>
## `stbvox_get_fragment_shader_alpha_only`

Returns the (currently GLSL-only) fragment shader. You can override the lighting and fogging calculations by appending data to the end of these; see the #define documentation for more information.

### Arguments

No arguments.

**LMX result type:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_fragment_shader_alpha_only ( void )
```

**Native result:** `STBVXDEC char *`.

**Call shape [`stbvox_get_fragment_shader_alpha_only`](../image.lm2#L78050):**

```lm2
image\stb\stbvox_get_fragment_shader_alpha_only()
```

**Implementation in header:** [stb_voxel_render.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-1981) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037)

Source: [stb_voxel_render.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-520) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037) · [stb_voxel_render.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-525) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_47a5add2bf4f4318"></a>
## `stbvox_get_input_description`

Selects which mesh the mesher will output to (see previous function) if the input doesn't specify a per-voxel selector. (I doubt this is useful, but it's here just in case.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |

**LMX result type:** `@STBVXDEC_stbvox_input_description`.

```c
STBVXDEC stbvox_input_description * stbvox_get_input_description ( stbvox_mesh_maker * mm )
```

**Native result:** `STBVXDEC stbvox_input_description *`.

**Call shape [`stbvox_get_input_description`](../image.lm2#L78269):**

```lm2
image\stb\stbvox_get_input_description(input_mm)
```

**Implementation in header:** [stb_voxel_render.h:3577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3577) · [LMX adapter: image.lm2:78262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78262)

Source: [stb_voxel_render.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-398) · [LMX adapter: image.lm2:78262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78262) · [stb_voxel_render.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-402) · [LMX adapter: image.lm2:78262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78262)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_894c56fd76f583d9"></a>
## `stbvox_get_quad_count`

Call this function to create mesh data for the currently configured set of input data. This appends to the currently configured mesh output buffer. Returns 1 on success. If there is not enough room in the buffer, it outputs as much as it can, and returns 0; you need to switch output buffers (either by calling stbvox_set_buffer to set new buffers, or by copying the data out and calling stbvox_reset_buffers), and then call this function again without changing any of the input parameters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `mesh` | `int` | Mesh index selecting one of the generated voxel meshes. † |

**LMX result type:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_quad_count ( stbvox_mesh_maker * mm , int mesh )
```

**Native result:** `STBVXDEC int`.

**Call shape [`stbvox_get_quad_count`](../image.lm2#L77840):**

```lm2
image\stb\stbvox_get_quad_count(input_mm input_mesh)
```

<details>
<summary>Details from the library documentation</summary>

Note that this function appends; you can call it multiple times to
build a single mesh. For example, caveview uses chunks that are
32x32x255, but builds the mesh for it by processing 32x32x16 at atime
(this is faster as it is reuses the same 34x34x18 input buffers rather
than needing 34x34x257 input buffers).

Once you're done creating a mesh into a given buffer,
consider the following functions:

</details>

**Implementation in header:** [stb_voxel_render.h:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3572) · [LMX adapter: image.lm2:77829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77829)

Source: [stb_voxel_render.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-447) · [LMX adapter: image.lm2:77829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77829) · [stb_voxel_render.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-464) · [LMX adapter: image.lm2:77829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77829) · [stb_voxel_render.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-464) · [LMX adapter: image.lm2:77829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77829)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_33173954bd4faaad"></a>
## `stbvox_get_transform`

Returns the bounds for the mesh in global coordinates. Use this for e.g. frustum culling the mesh. @BUG: this just uses the values from stbvox_set_input_range(), so if you build by appending multiple values, this will be wrong, and you need to set stbvox_set_input_range() to the full size. Someday this will switch to tracking the actual bounds of the *mesh*, though.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `transform` | `@[][3]float` | Result matrix describing the voxel-mesh coordinate transform. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_get_transform ( stbvox_mesh_maker * mm , float transform [ 3 ] [ 3 ] )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_get_transform`](../image.lm2#L77824):**

```lm2
image\stb\stbvox_get_transform(input_mm input_transform)
```

**Implementation in header:** [stb_voxel_render.h:3599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3599) · [LMX adapter: image.lm2:77813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77813)

Source: [stb_voxel_render.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-485) · [LMX adapter: image.lm2:77813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77813) · [stb_voxel_render.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-492) · [LMX adapter: image.lm2:77813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77813) · [stb_voxel_render.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-492) · [LMX adapter: image.lm2:77813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77813)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_4e6ed1e86da81520"></a>
## `stbvox_get_uniform_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@stbvox_uniform_info` | Result structure describing the selected voxel shader uniform. † |
| `uniform` | `int` | Identifier of the voxel shader uniform to inspect. † |

**LMX result type:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_get_uniform_info ( stbvox_uniform_info * info , int uniform )
```

**Native result:** `STBVXDEC int`.

**Call shape [`stbvox_get_uniform_info`](../image.lm2#L77949):**

```lm2
image\stb\stbvox_get_uniform_info(input_info input_uniform)
```

**Implementation in header:** [stb_voxel_render.h:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-2007) · [LMX adapter: image.lm2:77942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77942)

Source: [stb_voxel_render.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-532) · [LMX adapter: image.lm2:77942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77942) · [stb_voxel_render.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-532) · [LMX adapter: image.lm2:77942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77942)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_f74867018c1588ee"></a>
## `stbvox_get_vertex_shader`

Call this function if you're done with the current output buffer but want to reuse it (e.g. you're done appending with stbvox_make_mesh and you've copied the data out to your graphics API so can reuse the buffer).

### Arguments

No arguments.

**LMX result type:** `@STBVXDEC_char`.

```c
STBVXDEC char * stbvox_get_vertex_shader ( void )
```

**Native result:** `STBVXDEC char *`.

**Call shape [`stbvox_get_vertex_shader`](../image.lm2#L78057):**

```lm2
image\stb\stbvox_get_vertex_shader()
```

<details>
<summary>Details from the library documentation</summary>

///////////////////////////////////////////////////////////////////////////

RENDERING

</details>

**Implementation in header:** [stb_voxel_render.h:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-1971) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037)

Source: [stb_voxel_render.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-506) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037) · [stb_voxel_render.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-516) · [LMX adapter: image.lm2:78037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78037)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_96928e739589ca31"></a>
## `stbvox_init_mesh_maker`

///////////////////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_init_mesh_maker ( stbvox_mesh_maker * mm )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_init_mesh_maker`](../image.lm2#L78249):**

```lm2
image\stb\stbvox_init_mesh_maker(input_mm)
```

<details>
<summary>Details from the library documentation</summary>

CONFIGURATION MACROS

#define STBVOX_CONFIG_MODE <integer>           // REQUIRED
Configures the overall behavior of stb_voxel_render. This
can affect the shaders, the uniform info, and other things.
(If you need more than one mode in the same app, you can
use STB_VOXEL_RENDER_STATIC to create multiple versions
in separate files, and then wrap them.)

Mode value       Meaning
0               Textured blocks, 32-byte quads
1               Textured blocks, 20-byte quads
20               Untextured blocks, 32-byte quads
21               Untextured blocks, 20-byte quads

#define STBVOX_CONFIG_PRECISION_Z  <integer>   // OPTIONAL
Defines the number of bits of fractional position for Z.
Only 0 or 1 are valid. 1 is the default. If 0, then a
single mesh has twice the legal Z range; e.g. in
modes 0,1,20,21, Z in the mesh can extend to 511 instead
of 255. However, half-height blocks cannot be used.

All of the following are just #ifdef tested so need no values, and are optional.

STBVOX_CONFIG_BLOCKTYPE_SHORT
use unsigned 16-bit values for 'blocktype' in the input instead of 8-bit values

STBVOX_CONFIG_OPENGL_MODELVIEW
use the gl_ModelView matrix rather than the explicit uniform

STBVOX_CONFIG_HLSL
NOT IMPLEMENTED! Define HLSL shaders instead of GLSL shaders

STBVOX_CONFIG_PREFER_TEXBUFFER
Stores many of the uniform arrays in texture buffers instead,
so they can be larger and may be more efficient on some hardware.

STBVOX_CONFIG_LIGHTING_SIMPLE
Creates a simple lighting engine with a single point light source
in addition to the default half-lambert ambient light.

STBVOX_CONFIG_LIGHTING
Declares a lighting function hook; you must append a lighting function
to the shader before compiling it:
vec3 compute_lighting(vec3 pos, vec3 norm, vec3 albedo, vec3 ambient);
'ambient' is the half-lambert ambient light with vertex ambient-occlusion applied

STBVOX_CONFIG_FOG_SMOOTHSTEP
Defines a simple unrealistic fog system designed to maximize
unobscured view distance while not looking too weird when things
emerge from the fog. Configured using an extra array element
in the STBVOX_UNIFORM_ambient uniform.

STBVOX_CONFIG_FOG
Defines a fog function hook; you must append a fog function to
the shader before compiling it:
vec3 compute_fog(vec3 color, vec3 relative_pos, float fragment_alpha);
"color" is the incoming pre-fogged color, fragment_alpha is the alpha value,
and relative_pos is the vector from the point to the camera in worldspace

STBVOX_CONFIG_DISABLE_TEX2
This disables all processing of texture 2 in the shader in case
you don't use it. Eventually this could be replaced with a mode
that omits the unused data entirely.

STBVOX_CONFIG_TEX1_EDGE_CLAMP
STBVOX_CONFIG_TEX2_EDGE_CLAMP
If you want to edge clamp the textures, instead of letting them wrap,
set this flag. By default stb_voxel_render relies on texture wrapping
to simplify texture coordinate generation. This flag forces it to do
it correctly, although there can still be minor artifacts.

STBVOX_CONFIG_ROTATION_IN_LIGHTING
Changes the meaning of the 'lighting' mesher input variable to also
store the rotation; see later discussion.

STBVOX_CONFIG_VHEIGHT_IN_LIGHTING
Changes the meaning of the 'lighting' mesher input variable to also
store the vheight; see later discussion. Cannot use both this and
the previous variable.

STBVOX_CONFIG_PREMULTIPLIED_ALPHA
Adjusts the shader calculations on the assumption that tex1.rgba,
tex2.rgba, and color.rgba all use premultiplied values, and that
the output of the fragment shader should be premultiplied.

STBVOX_CONFIG_UNPREMULTIPLY
Only meaningful if STBVOX_CONFIG_PREMULTIPLIED_ALPHA is defined.
Changes the behavior described above so that the inputs are
still premultiplied alpha, but the output of the fragment
shader is not premultiplied alpha. This is needed when allowing
non-unit alpha values but not doing alpha-blending (for example
when alpha testing).

///////////////////////////////////////////////////////////////////////////

MESHING

A mesh represents a (typically) small chunk of a larger world.
Meshes encode coordinates using small integers, so those
coordinates must be relative to some base location.
All of the coordinates in the functions below use
these relative coordinates unless explicitly stated
otherwise.

Input to the meshing step is documented further down

</details>

**Implementation in header:** [stb_voxel_render.h:3523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3523) · [LMX adapter: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78243)

Source: [stb_voxel_render.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-247) · [LMX adapter: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78243) · [stb_voxel_render.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-358) · [LMX adapter: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78243)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_48c07bffc0480c33"></a>
## `stbvox_make_mesh`

This sets the range of values in the 3D array for the voxels that the mesh generator will convert. The lower values are inclusive, the higher values are exclusive, so (0,0,0) to (16,16,16) generates mesh data associated with voxels up to (15,15,15) but no higher.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |

**LMX result type:** `STBVXDEC_int`.

```c
STBVXDEC int stbvox_make_mesh ( stbvox_mesh_maker * mm )
```

**Native result:** `STBVXDEC int`.

**Call shape [`stbvox_make_mesh`](../image.lm2#L78239):**

```lm2
image\stb\stbvox_make_mesh(input_mm)
```

<details>
<summary>Details from the library documentation</summary>

The mesh generate generates faces at the boundary between open space
and solid space but associates them with the solid space, so if (15,0,0)
is open and (16,0,0) is solid, then the mesh will contain the boundary
between them if x0 <= 16 and x1 > 16.

Note that the mesh generator will access array elements 1 beyond the
limits set in these parameters. For example, if you set the limits
to be (0,0,0) and (16,16,16), then the generator will access all of
the voxels between (-1,-1,-1) and (16,16,16), including (16,16,16).
You may have to do pointer arithmetic to make it work.

For example, caveview processes mesh chunks that are 32x32x16, but it
does this using input buffers that are 34x34x18.

The lower limits are x0 >= 0, y0 >= 0, and z0 >= 0.

The upper limits are mode dependent, but all the current methods are
limited to x1 < 127, y1 < 127, z1 < 255. Note that these are not
powers of two; if you want to use power-of-two chunks (to make
it efficient to decide which chunk a coordinate falls in), you're
limited to at most x1=64, y1=64, z1=128. For classic Minecraft-style
worlds with limited vertical extent, I recommend using a single
chunk for the entire height, which limits the height to 255 blocks
(one less than Minecraft), and only chunk the map in X & Y.

</details>

**Implementation in header:** [stb_voxel_render.h:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3492) · [LMX adapter: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78223)

Source: [stb_voxel_render.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-416) · [LMX adapter: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78223) · [stb_voxel_render.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-446) · [LMX adapter: image.lm2:78223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78223)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_352cb68408eab05c"></a>
## `stbvox_reset_buffers`

Returns the 'transform' data for the shader uniforms.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_reset_buffers ( stbvox_mesh_maker * mm )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_reset_buffers`](../image.lm2#L78258):**

```lm2
image\stb\stbvox_reset_buffers(input_mm)
```

<details>
<summary>Details from the library documentation</summary>

Returns the 'transform' data for the shader uniforms. It is your job to set this to the shader before drawing the mesh. It is the only uniform that needs to change per-mesh. Note that it is not a 3x3 matrix, but rather a scale to decode fixed point numbers as floats, a translate from relative to global space, and a special translation for texture coordinate generation that avoids floating-point precision issues. @TODO: currently we add the global translation to the vertex, than multiply by modelview, but this means if camera location and vertex are far from the origin, we lose precision. Need to make a special modelview with the translation (or some of it) factored out to avoid this.

</details>

**Implementation in header:** [stb_voxel_render.h:3543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3543) · [LMX adapter: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78243)

Source: [stb_voxel_render.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-493) · [LMX adapter: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78243) · [stb_voxel_render.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-505) · [LMX adapter: image.lm2:78243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-78243)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_1ff5891f545ded51"></a>
## `stbvox_set_buffer`

Call this function to initialize a mesh-maker context structure used to build meshes. You should have one context per thread that's building meshes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `mesh` | `int` | Mesh index selecting one of the generated voxel meshes. † |
| `slot` | `int` | Vertex-buffer slot within the selected mesh. † |
| `buffer` | `@` | Caller-provided output buffer for generated mesh data. † |
| `len` | `size_t` | Size of the supplied mesh output buffer in bytes. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_buffer ( stbvox_mesh_maker * mm , int mesh , int slot , void * buffer , size_t len )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_set_buffer`](../image.lm2#L77937):**

```lm2
image\stb\stbvox_set_buffer(input_mm input_mesh input_slot input_buffer input_len)
```

**Implementation in header:** [stb_voxel_render.h:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3552) · [LMX adapter: image.lm2:77923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77923)

Source: [stb_voxel_render.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-359) · [LMX adapter: image.lm2:77923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77923) · [stb_voxel_render.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-363) · [LMX adapter: image.lm2:77923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77923) · [stb_voxel_render.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-363) · [LMX adapter: image.lm2:77923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77923)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_e807f3f0c7e7629b"></a>
## `stbvox_set_default_mesh`

Returns how much of a given buffer will get used per quad. This allows you to choose correct relative sizes for each buffer, although the values are fixed based on the configuration you've selected at compile time, and the details are described in stbvox_set_buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `mesh` | `int` | Mesh index selecting one of the generated voxel meshes. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_default_mesh ( stbvox_mesh_maker * mm , int mesh )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_set_default_mesh`](../image.lm2#L77854):**

```lm2
image\stb\stbvox_set_default_mesh(input_mm input_mesh)
```

**Implementation in header:** [stb_voxel_render.h:3567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3567) · [LMX adapter: image.lm2:77844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77844)

Source: [stb_voxel_render.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-392) · [LMX adapter: image.lm2:77844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77844) · [stb_voxel_render.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-397) · [LMX adapter: image.lm2:77844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77844) · [stb_voxel_render.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-397) · [LMX adapter: image.lm2:77844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77844)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_8bb6498540afc200"></a>
## `stbvox_set_input_range`

This sets the stride between successive elements of the 3D arrays in the stbvox_input_description. Z values are always stored consecutively. (The preferred coordinate system for stbvox is X right, Y forwards, Z up.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `x0` | `int` | Lower bound of the input voxel range on the x axis. † |
| `y0` | `int` | Lower bound of the input voxel range on the y axis. † |
| `z0` | `int` | Lower bound of the input voxel range on the z axis. † |
| `x1` | `int` | Upper bound of the input voxel range on the x axis. † |
| `y1` | `int` | Upper bound of the input voxel range on the y axis. † |
| `z1` | `int` | Upper bound of the input voxel range on the z axis. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_input_range ( stbvox_mesh_maker * mm , int x0 , int y0 , int z0 , int x1 , int y1 , int z1 )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_set_input_range`](../image.lm2#L77918):**

```lm2
image\stb\stbvox_set_input_range(input_mm input_x0 input_y0 input_z0 input_x1 input_y1 input_z1)
```

**Implementation in header:** [stb_voxel_render.h:3582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3582) · [LMX adapter: image.lm2:77904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77904)

Source: [stb_voxel_render.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-411) · [LMX adapter: image.lm2:77904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77904) · [stb_voxel_render.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-415) · [LMX adapter: image.lm2:77904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77904) · [stb_voxel_render.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-415) · [LMX adapter: image.lm2:77904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77904)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_5f1ff31e3abe52cd"></a>
## `stbvox_set_input_stride`

This function call returns a pointer to the stbvox_input_description part of stbvox_mesh_maker (which you should otherwise treat as opaque). You zero this structure, then fill out the relevant pointers to the data describing your voxel object/world.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `x_stride_in_elements` | `int` | Stride between adjacent input voxels on the x axis, in elements. † |
| `y_stride_in_elements` | `int` | Stride between adjacent input voxel rows on the y axis, in elements. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_input_stride ( stbvox_mesh_maker * mm , int x_stride_in_elements , int y_stride_in_elements )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_set_input_stride`](../image.lm2#L77882):**

```lm2
image\stb\stbvox_set_input_stride(input_mm input_x_stride_in_elements input_y_stride_in_elements)
```

<details>
<summary>Details from the library documentation</summary>

See further documentation at the description of stbvox_input_description below.

</details>

**Implementation in header:** [stb_voxel_render.h:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3636) · [LMX adapter: image.lm2:77871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77871)

Source: [stb_voxel_render.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-403) · [LMX adapter: image.lm2:77871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77871) · [stb_voxel_render.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-410) · [LMX adapter: image.lm2:77871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77871) · [stb_voxel_render.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-410) · [LMX adapter: image.lm2:77871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77871)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_7a680001d3816fa5"></a>
## `stbvox_set_mesh_coordinates`

Returns the number of quads in the mesh currently generated by mm. This is the sum of all consecutive stbvox_make_mesh runs appending to the same buffer. 'mesh' distinguishes between the multiple user meshes available via 'selector' or stbvox_set_default_mesh.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@stbvox_mesh_maker` | Voxel-mesh generation context. † |
| `x` | `int` | Mesh origin coordinate on the x axis. † |
| `y` | `int` | Mesh origin coordinate on the y axis. † |
| `z` | `int` | Mesh origin coordinate on the z axis. † |

**LMX result type:** `STBVXDEC_void`.

```c
STBVXDEC void stbvox_set_mesh_coordinates ( stbvox_mesh_maker * mm , int x , int y , int z )
```

**Native result:** `STBVXDEC void`.

**Call shape [`stbvox_set_mesh_coordinates`](../image.lm2#L77899):**

```lm2
image\stb\stbvox_set_mesh_coordinates(input_mm input_x input_y input_z)
```

<details>
<summary>Details from the library documentation</summary>

Typically you use this function when you're done building the mesh
and want to record how to draw it.

Note that there are no index buffers; the data stored in the buffers
should be drawn as quads (e.g. with GL_QUAD); if your API does not
support quads, you can create a single index buffer large enough to
draw your largest vertex buffer, and reuse it for every rendering.
(Note that if you use 32-bit indices, you'll use 24 bytes of bandwidth
per quad, more than the 20 bytes for the vertex/face mesh data.)

</details>

**Implementation in header:** [stb_voxel_render.h:3629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-3629) · [LMX adapter: image.lm2:77887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77887)

Source: [stb_voxel_render.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-465) · [LMX adapter: image.lm2:77887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77887) · [stb_voxel_render.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-480) · [LMX adapter: image.lm2:77887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77887) · [stb_voxel_render.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-480) · [LMX adapter: image.lm2:77887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-77887)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)


<a id="method-capi_106a58ff7d7712fd"></a>
## `strkey`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Integer key converted to the test helper string representation. † |

**LMX result type:** `@char`.

```c
char * strkey ( int n )
```

**Native result:** `char *`.

**Call shape [`strkey`](../image.lm2#L76025):**

```lm2
image\stb\strkey(input_n)
```

<a id="worked-capi_106a58ff7d7712fd"></a>
**LMX example · `strkey`**

Save the address returned by `strkey` and check it before accessing the data.

```lm2
@char: address := image\stb\strkey(n)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [stb_ds.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1672) · [LMX adapter: image.lm2:76020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76020)

Source: [stb_ds.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1672) · [LMX adapter: image.lm2:76020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76020) · [stb_ds.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1672) · [LMX adapter: image.lm2:76020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-76020)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)
