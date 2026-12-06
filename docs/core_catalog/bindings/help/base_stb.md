# base:stb — method reference

Pinned source version: `snapshot 6b5799bae8a1`. License: MIT OR public-domain dedication; оба варианта сохранены.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_9ffe55bb7492a493"></a>
## `hexwave_change`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hex` | `HexWave *` | Parameter of the source C declaration. |
| `reflect` | `int` | Parameter of the source C declaration. |
| `peak_time` | `float` | Parameter of the source C declaration. |
| `half_height` | `float` | Parameter of the source C declaration. |
| `zero_wait` | `float` | Parameter of the source C declaration. |

```c
STB_HEXWAVE_DEF void hexwave_change ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )
```

see docs above for description

reflect is tested as 0 or non-zero
peak_time is clamped to 0..1
half_height is not clamped
zero_wait is clamped to 0..1

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape:**

```lm2
image\stb\hexwave_change(hex := input_hex; reflect := input_reflect; peak_time := input_peak_time; half_height := input_half_height; zero_wait := input_zero_wait)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_hexwave.h:242](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L242) · [stb_hexwave.h:249](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L249)


<a id="method-capi_612c5e95808b5b36"></a>
## `hexwave_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hex` | `HexWave *` | Parameter of the source C declaration. |
| `reflect` | `int` | Parameter of the source C declaration. |
| `peak_time` | `float` | Parameter of the source C declaration. |
| `half_height` | `float` | Parameter of the source C declaration. |
| `zero_wait` | `float` | Parameter of the source C declaration. |

```c
STB_HEXWAVE_DEF void hexwave_create ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )
```

user_buffer: pass in same parameter as passed to hexwave_init

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape:**

```lm2
image\stb\hexwave_create(hex := input_hex; reflect := input_reflect; peak_time := input_peak_time; half_height := input_half_height; zero_wait := input_zero_wait)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_hexwave.h:239](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L239) · [stb_hexwave.h:241](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L241)


<a id="method-capi_16f4cf6b52e69e2f"></a>
## `hexwave_generate_samples`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `output` | `float *` | Parameter of the source C declaration. |
| `num_samples` | `int` | Parameter of the source C declaration. |
| `hex` | `HexWave *` | Parameter of the source C declaration. |
| `freq` | `float` | Parameter of the source C declaration. |

```c
STB_HEXWAVE_DEF void hexwave_generate_samples ( float * output , int num_samples , HexWave * hex , float freq )
```

see docs

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape:**

```lm2
image\stb\hexwave_generate_samples(output := input_output; num_samples := input_num_samples; hex := input_hex; freq := input_freq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_hexwave.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L250) · [stb_hexwave.h:252](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L252)


<a id="method-capi_bb1dbabe2b2e2978"></a>
## `hexwave_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `width` | `int` | Parameter of the source C declaration. |
| `oversample` | `int` | Parameter of the source C declaration. |
| `user_buffer` | `float *` | Parameter of the source C declaration. |

```c
STB_HEXWAVE_DEF void hexwave_init ( int width , int oversample , float * user_buffer )
```

buffer should be NULL or must be 4*(width*(oversample+1)*2 +

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape:**

```lm2
image\stb\hexwave_init(width := input_width; oversample := input_oversample; user_buffer := input_user_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_hexwave.h:556](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L556) · [stb_hexwave.h:228](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L228)


<a id="method-capi_91d4e43789850ccd"></a>
## `hexwave_shutdown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `user_buffer` | `float *` | optional, if provided the library will perform no allocations. |

```c
STB_HEXWAVE_DEF void hexwave_shutdown ( float * user_buffer )
```

width: size of BLEP, from 4..64, larger is slower & more memory but less aliasing oversample: 2+, number of subsample positions, larger uses more memory but less noise 16*width*(oversample+1) bytes, must stay allocated as long as library is used technically it only needs: 8*( width * (oversample + 1)) + 8*((width * oversample) + 1) bytes

width can be larger than 64 if you define STB_HEXWAVE_MAX_BLEP_LENGTH to a larger value

**Native result:** `STB_HEXWAVE_DEF void`.

**Call shape:**

```lm2
image\stb\hexwave_shutdown(user_buffer := input_user_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_hexwave.h:229](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L229) · [stb_hexwave.h:238](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L238)


<a id="method-capi_4b76c15cc15e2fe9"></a>
## `stb_c_lexer_get_location`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lexer` | `const stb_lexer *` | Parameter of the source C declaration. |
| `where` | `const char *` | Parameter of the source C declaration. |
| `loc` | `stb_lex_location *` | Parameter of the source C declaration. |

```c
extern void stb_c_lexer_get_location ( const stb_lexer * lexer , const char * where , stb_lex_location * loc )
```

this function returns non-zero if a token is parsed, or 0 if at EOF Output: - lexer->token is the token ID, which is unicode code point for a single-char token, < 0 for a multichar or eof or error - lexer->real_number is a double constant value for CLEX_floatlit, or CLEX_intlit if STB_C_LEX_INTEGERS_AS_DOUBLES - lexer->int_number is an integer constant for CLEX_intlit if !STB_C_LEX_INTEGERS_AS_DOUBLES, or character for CLEX_charlit - lexer->string is a 0-terminated string for CLEX_dqstring or CLEX_sqstring or CLEX_id - lexer->string_len is the byte length of lexer->string

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stb_c_lexer_get_location(lexer := input_lexer; where := input_where; loc := input_loc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_c_lexer.h:164](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L164) · [stb_c_lexer.h:172](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L172)


<a id="method-capi_1afa0594bb19df85"></a>
## `stb_c_lexer_get_token`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lexer` | `stb_lexer *` | Parameter of the source C declaration. |

```c
extern int stb_c_lexer_get_token ( stb_lexer * lexer )
```

this function initialize the 'lexer' structure Input: - input_stream points to the file to parse, loaded into memory - input_stream_end points to the end of the file, or NULL if you use 0-for-EOF - string_store is storage the lexer can use for storing parsed strings and identifiers - store_length is the length of that storage

Note, if input_stream_end is NULL, then the input string must be NUL-terminated,
and it is legal to use STB_C_LEX_USE_STDLIB to parse numbers. If you want to use
non-NULL input_stream_end, STB_C_LEX_USE_STDLIB must be set to N, otherwise the
library will just return parse errors.

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stb_c_lexer_get_token(lexer := input_lexer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_c_lexer.h:151](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L151) · [stb_c_lexer.h:163](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L163)


<a id="method-capi_66dcdec71640afa6"></a>
## `stb_c_lexer_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lexer` | `stb_lexer *` | Parameter of the source C declaration. |
| `input_stream` | `const char *` | Parameter of the source C declaration. |
| `input_stream_end` | `const char *` | Parameter of the source C declaration. |
| `string_store` | `char *` | Parameter of the source C declaration. |
| `store_length` | `int` | Parameter of the source C declaration. |

```c
extern void stb_c_lexer_init ( stb_lexer * lexer , const char * input_stream , const char * input_stream_end , char * string_store , int store_length )
```

API function

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stb_c_lexer_init(lexer := input_lexer; input_stream := input_input_stream; input_stream_end := input_input_stream_end; string_store := input_string_store; store_length := input_store_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_c_lexer.h:297](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L297) · [stb_c_lexer.h:150](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L150)


<a id="method-capi_53676c15ead4d085"></a>
## `stb_compress_bc4_block`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `unsigned char *` | Parameter of the source C declaration. |
| `src_r_one_byte_per_pixel` | `const unsigned char *` | Parameter of the source C declaration. |

```c
STBDDEF void stb_compress_bc4_block ( unsigned char * dest , const unsigned char * src_r_one_byte_per_pixel )
```

**Native result:** `STBDDEF void`.

**Call shape:**

```lm2
image\stb\stb_compress_bc4_block(dest := input_dest; src_r_one_byte_per_pixel := input_src_r_one_byte_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_dxt.h:60](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e54211c2571b933"></a>
## `stb_compress_bc5_block`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `unsigned char *` | Parameter of the source C declaration. |
| `src_rg_two_byte_per_pixel` | `const unsigned char *` | Parameter of the source C declaration. |

```c
STBDDEF void stb_compress_bc5_block ( unsigned char * dest , const unsigned char * src_rg_two_byte_per_pixel )
```

**Native result:** `STBDDEF void`.

**Call shape:**

```lm2
image\stb\stb_compress_bc5_block(dest := input_dest; src_rg_two_byte_per_pixel := input_src_rg_two_byte_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_dxt.h:61](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a195492b4a42878c"></a>
## `stb_compress_dxt_block`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `unsigned char *` | Parameter of the source C declaration. |
| `src_rgba_four_bytes_per_pixel` | `const unsigned char *` | Parameter of the source C declaration. |
| `alpha` | `int` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
STBDDEF void stb_compress_dxt_block ( unsigned char * dest , const unsigned char * src_rgba_four_bytes_per_pixel , int alpha , int mode )
```

**Native result:** `STBDDEF void`.

**Call shape:**

```lm2
image\stb\stb_compress_dxt_block(dest := input_dest; src_rgba_four_bytes_per_pixel := input_src_rgba_four_bytes_per_pixel; alpha := input_alpha; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_dxt.h:59](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_dxt.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6da1feb467611d74"></a>
## `stb_div_eucl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Parameter of the source C declaration. |
| `value_to_divide_by` | `int` | Parameter of the source C declaration. |

```c
extern int stb_div_eucl ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stb_div_eucl(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_divide.h:83](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39ab95dbb7d5c659"></a>
## `stb_div_floor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Parameter of the source C declaration. |
| `value_to_divide_by` | `int` | Parameter of the source C declaration. |

```c
extern int stb_div_floor ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stb_div_floor(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_divide.h:82](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39e65f8f6d8fb969"></a>
## `stb_div_trunc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Parameter of the source C declaration. |
| `value_to_divide_by` | `int` | Parameter of the source C declaration. |

```c
extern int stb_div_trunc ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stb_div_trunc(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_divide.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_10bb9e9335d8c255"></a>
## `stb_include_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `inject` | `const char *` | Parameter of the source C declaration. |
| `path_to_includes` | `const char *` | Parameter of the source C declaration. |
| `error` | `char [ 256 ]` | Parameter of the source C declaration. |

```c
char * stb_include_file ( const char * filename , const char * inject , const char * path_to_includes , char error [ 256 ] )
```

Load the file 'filename' and do include-processing on the string therein. note that 'filename' is opened directly; 'path_to_includes' is not used. To free the return value, pass it to stb_include_free()

**Native result:** `char *`.

**Call shape:**

```lm2
image\stb\stb_include_file(filename := input_filename; inject := input_inject; path_to_includes := input_path_to_includes; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_include.h:76](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L76) · [stb_include.h:78](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L78)


<a id="method-capi_2fc037672ca2e91b"></a>
## `stb_include_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `char *` | Parameter of the source C declaration. |

```c
void stb_include_free ( char * p )
```

Free return values of stb_include_xxx

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stb_include_free(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_include.h:80](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L80) · [stb_include.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L81)


<a id="method-capi_c5643ba4d958ca38"></a>
## `stb_include_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |
| `inject` | `const char *` | Parameter of the source C declaration. |
| `path_to_includes` | `const char *` | Parameter of the source C declaration. |
| `filename_for_line_directive` | `const char *` | Parameter of the source C declaration. |
| `error` | `char [ 256 ]` | Parameter of the source C declaration. |

```c
char * stb_include_string ( const char * str , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

Do include-processing on the string 'str'. To free the return value, pass it to stb_include_free()

**Native result:** `char *`.

**Call shape:**

```lm2
image\stb\stb_include_string(str := input_str; inject := input_inject; path_to_includes := input_path_to_includes; filename_for_line_directive := input_filename_for_line_directive; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_include.h:70](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L70) · [stb_include.h:71](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L71)


<a id="method-capi_8d28245e2bee953e"></a>
## `stb_include_strings`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `strs` | `const char * *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `inject` | `const char *` | Parameter of the source C declaration. |
| `path_to_includes` | `const char *` | Parameter of the source C declaration. |
| `filename_for_line_directive` | `const char *` | Parameter of the source C declaration. |
| `error` | `char [ 256 ]` | Parameter of the source C declaration. |

```c
char * stb_include_strings ( const char * * strs , int count , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )
```

Concatenate the strings 'strs' and do include-processing on the result. To free the return value, pass it to stb_include_free()

**Native result:** `char *`.

**Call shape:**

```lm2
image\stb\stb_include_strings(strs := input_strs; count := input_count; inject := input_inject; path_to_includes := input_path_to_includes; filename_for_line_directive := input_filename_for_line_directive; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_include.h:73](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L73) · [stb_include.h:74](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L74)


<a id="method-capi_a84a54298b712ddd"></a>
## `stb_leakcheck_calloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nelem` | `size_t` | Parameter of the source C declaration. |
| `sz` | `size_t` | Parameter of the source C declaration. |
| `file` | `const char *` | Parameter of the source C declaration. |
| `line` | `int` | Parameter of the source C declaration. |

```c
extern void * stb_leakcheck_calloc ( size_t nelem , size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Call shape:**

```lm2
image\stb\stb_leakcheck_calloc(nelem := input_nelem; sz := input_sz; file := input_file; line := input_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_leakcheck.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L158)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3cbc31fd45903c4e"></a>
## `stb_leakcheck_dumpmem`

### Arguments

No arguments.

```c
extern void stb_leakcheck_dumpmem ( void )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stb_leakcheck_dumpmem()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stb_leakcheck.h:161](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c2ebc08b984b8042"></a>
## `stb_leakcheck_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |

```c
extern void stb_leakcheck_free ( void * ptr )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stb_leakcheck_free(ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_leakcheck.h:160](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L160)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07a8956af23d230e"></a>
## `stb_leakcheck_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sz` | `size_t` | Parameter of the source C declaration. |
| `file` | `const char *` | Parameter of the source C declaration. |
| `line` | `int` | Parameter of the source C declaration. |

```c
extern void * stb_leakcheck_malloc ( size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Call shape:**

```lm2
image\stb\stb_leakcheck_malloc(sz := input_sz; file := input_file; line := input_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_leakcheck.h:157](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L157)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe7effb7d0d8e951"></a>
## `stb_leakcheck_realloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |
| `sz` | `size_t` | Parameter of the source C declaration. |
| `file` | `const char *` | Parameter of the source C declaration. |
| `line` | `int` | Parameter of the source C declaration. |

```c
extern void * stb_leakcheck_realloc ( void * ptr , size_t sz , const char * file , int line )
```

**Native result:** `void *`.

**Call shape:**

```lm2
image\stb\stb_leakcheck_realloc(ptr := input_ptr; sz := input_sz; file := input_file; line := input_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_leakcheck.h:159](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L159)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb06337e95c622d7"></a>
## `stb_mod_eucl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Parameter of the source C declaration. |
| `value_to_divide_by` | `int` | Parameter of the source C declaration. |

```c
extern int stb_mod_eucl ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stb_mod_eucl(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_divide.h:86](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf6cf2931639ebc3"></a>
## `stb_mod_floor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Parameter of the source C declaration. |
| `value_to_divide_by` | `int` | Parameter of the source C declaration. |

```c
extern int stb_mod_floor ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stb_mod_floor(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_divide.h:85](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b1fcd9f44886e77"></a>
## `stb_mod_trunc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value_to_be_divided` | `int` | Parameter of the source C declaration. |
| `value_to_divide_by` | `int` | Parameter of the source C declaration. |

```c
extern int stb_mod_trunc ( int value_to_be_divided , int value_to_divide_by )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stb_mod_trunc(value_to_be_divided := input_value_to_be_divided; value_to_divide_by := input_value_to_divide_by)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_divide.h:84](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1c35c9c4e3f33b4"></a>
## `stb_perlin_fbm_noise3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |
| `z` | `float` | Parameter of the source C declaration. |
| `lacunarity` | `float` | Parameter of the source C declaration. |
| `gain` | `float` | Parameter of the source C declaration. |
| `octaves` | `int` | Parameter of the source C declaration. |

```c
extern float stb_perlin_fbm_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )
```

**Native result:** `float`.

**Call shape:**

```lm2
math\stb\stb_perlin_fbm_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; octaves := input_octaves)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_perlin.h:121](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43db81fc6c524cbf"></a>
## `stb_perlin_noise3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |
| `z` | `float` | Parameter of the source C declaration. |
| `x_wrap` | `int` | Parameter of the source C declaration. |
| `y_wrap` | `int` | Parameter of the source C declaration. |
| `z_wrap` | `int` | Parameter of the source C declaration. |

```c
extern float stb_perlin_noise3 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap )
```

**Native result:** `float`.

**Call shape:**

```lm2
math\stb\stb_perlin_noise3(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_perlin.h:111](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31e77bc04acc5963"></a>
## `stb_perlin_noise3_derivatives`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |
| `z` | `float` | Parameter of the source C declaration. |
| `x_wrap` | `int` | Parameter of the source C declaration. |
| `y_wrap` | `int` | Parameter of the source C declaration. |
| `z_wrap` | `int` | Parameter of the source C declaration. |
| `seed` | `int` | Parameter of the source C declaration. |
| `dx` | `float *` | Parameter of the source C declaration. |
| `dy` | `float *` | Parameter of the source C declaration. |
| `dz` | `float *` | Parameter of the source C declaration. |

```c
extern float stb_perlin_noise3_derivatives ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed , float * dx , float * dy , float * dz )
```

**Native result:** `float`.

**Call shape:**

```lm2
math\stb\stb_perlin_noise3_derivatives(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed; dx := input_dx; dy := input_dy; dz := input_dz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_perlin.h:119](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ce1760ce1111811"></a>
## `stb_perlin_noise3_seed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |
| `z` | `float` | Parameter of the source C declaration. |
| `x_wrap` | `int` | Parameter of the source C declaration. |
| `y_wrap` | `int` | Parameter of the source C declaration. |
| `z_wrap` | `int` | Parameter of the source C declaration. |
| `seed` | `int` | Parameter of the source C declaration. |

```c
extern float stb_perlin_noise3_seed ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed )
```

**Native result:** `float`.

**Call shape:**

```lm2
math\stb\stb_perlin_noise3_seed(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_perlin.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83d6ee6775c718ed"></a>
## `stb_perlin_noise3_wrap_nonpow2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |
| `z` | `float` | Parameter of the source C declaration. |
| `x_wrap` | `int` | Parameter of the source C declaration. |
| `y_wrap` | `int` | Parameter of the source C declaration. |
| `z_wrap` | `int` | Parameter of the source C declaration. |
| `seed` | `unsigned char` | Parameter of the source C declaration. |

```c
extern float stb_perlin_noise3_wrap_nonpow2 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , unsigned char seed )
```

**Native result:** `float`.

**Call shape:**

```lm2
math\stb\stb_perlin_noise3_wrap_nonpow2(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_perlin.h:118](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6193233e15f55521"></a>
## `stb_perlin_ridge_noise3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |
| `z` | `float` | Parameter of the source C declaration. |
| `lacunarity` | `float` | Parameter of the source C declaration. |
| `gain` | `float` | Parameter of the source C declaration. |
| `offset` | `float` | Parameter of the source C declaration. |
| `octaves` | `int` | Parameter of the source C declaration. |

```c
extern float stb_perlin_ridge_noise3 ( float x , float y , float z , float lacunarity , float gain , float offset , int octaves )
```

**Native result:** `float`.

**Call shape:**

```lm2
math\stb\stb_perlin_ridge_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; offset := input_offset; octaves := input_octaves)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_perlin.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8740dbae905613df"></a>
## `stb_perlin_turbulence_noise3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `float` | Parameter of the source C declaration. |
| `y` | `float` | Parameter of the source C declaration. |
| `z` | `float` | Parameter of the source C declaration. |
| `lacunarity` | `float` | Parameter of the source C declaration. |
| `gain` | `float` | Parameter of the source C declaration. |
| `octaves` | `int` | Parameter of the source C declaration. |

```c
extern float stb_perlin_turbulence_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )
```

**Native result:** `float`.

**Call shape:**

```lm2
math\stb\stb_perlin_turbulence_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; octaves := input_octaves)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_perlin.h:122](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c40e5826bd2e1d6"></a>
## `stbcc_get_unique_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `g` | `stbcc_grid *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
extern unsigned int stbcc_get_unique_id ( stbcc_grid * g , int x , int y )
```

get a unique id for the connected component this is in; it's not necessarily small, you'll need a hash table or something to remap it (or just use

**Native result:** `unsigned int`.

**Call shape:**

```lm2
image\stb\stbcc_get_unique_id(g := input_g; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_connected_components.h:133](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L133) · [stb_connected_components.h:135](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L135)


<a id="method-capi_f4f68748e9e2c5b4"></a>
## `stbcc_grid_sizeof`

### Arguments

No arguments.

```c
extern size_t stbcc_grid_sizeof ( void )
```

///////////////////////////////////////////////////////////////////////////////////////

initialization

you allocate the grid data structure to this size (note that it will be very big!!!)

**Native result:** `size_t`.

**Call shape:**

```lm2
image\stb\stbcc_grid_sizeof()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stb_connected_components.h:95](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L95) · [stb_connected_components.h:101](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L101)


<a id="method-capi_467a2d02c0bdd49f"></a>
## `stbcc_init_grid`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `g` | `stbcc_grid *` | Parameter of the source C declaration. |
| `map` | `unsigned char *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |

```c
extern void stbcc_init_grid ( stbcc_grid * g , unsigned char * map , int w , int h )
```

initialize the grid, value of map[] is 0 = traversable, non-0 is solid

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbcc_init_grid(g := input_g; map := input_map; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_connected_components.h:103](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L103) · [stb_connected_components.h:104](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L104)


<a id="method-capi_10bfab31d13a94a6"></a>
## `stbcc_query_grid_node_connection`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `g` | `stbcc_grid *` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |

```c
extern int stbcc_query_grid_node_connection ( stbcc_grid * g , int x1 , int y1 , int x2 , int y2 )
```

query if two grid squares are reachable from each other

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbcc_query_grid_node_connection(g := input_g; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_connected_components.h:116](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L116) · [stb_connected_components.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L117)


<a id="method-capi_f782f266dbbe23e2"></a>
## `stbcc_query_grid_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `g` | `stbcc_grid *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
extern int stbcc_query_grid_open ( stbcc_grid * g , int x , int y )
```

query the grid data structure for whether a given square is open or not

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbcc_query_grid_open(g := input_g; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_connected_components.h:130](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L130) · [stb_connected_components.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L131)


<a id="method-capi_487151b028e10e0b"></a>
## `stbcc_update_batch_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `g` | `stbcc_grid *` | Parameter of the source C declaration. |

```c
extern void stbcc_update_batch_begin ( stbcc_grid * g )
```

///////////////////////////////////////////////////////////////////////////////////////

bonus functions

wrap multiple stbcc_update_grid calls in these function to compute
multiple updates more efficiently; cannot make queries inside batch

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbcc_update_batch_begin(g := input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_connected_components.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L120) · [stb_connected_components.h:127](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L127)


<a id="method-capi_bec6d8d551a229a3"></a>
## `stbcc_update_batch_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `g` | `stbcc_grid *` | Parameter of the source C declaration. |

```c
extern void stbcc_update_batch_end ( stbcc_grid * g )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbcc_update_batch_end(g := input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_connected_components.h:128](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_becf28a738447ad2"></a>
## `stbcc_update_grid`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `g` | `stbcc_grid *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `solid` | `int` | Parameter of the source C declaration. |

```c
extern void stbcc_update_grid ( stbcc_grid * g , int x , int y , int solid )
```

///////////////////////////////////////////////////////////////////////////////////////

main functionality

update a grid square state, 0 = traversable, non-0 is solid
i can add a batch-update if it's needed

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbcc_update_grid(g := input_g; x := input_x; y := input_y; solid := input_solid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_connected_components.h:107](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L107) · [stb_connected_components.h:114](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_connected_components.h#L114)


<a id="method-capi_5af6aae7126dd558"></a>
## `stbds_arrfreef`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |

```c
extern void stbds_arrfreef ( void * a )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\stb\stbds_arrfreef(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L535)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c35c966fdd19f62"></a>
## `stbds_arrgrowf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |
| `elemsize` | `size_t` | Parameter of the source C declaration. |
| `addlen` | `size_t` | Parameter of the source C declaration. |
| `min_cap` | `size_t` | Parameter of the source C declaration. |

```c
extern void * stbds_arrgrowf ( void * a , size_t elemsize , size_t addlen , size_t min_cap )
```

stbds_arr implementation

int *prev_allocs[65536];
int num_prev;

**Native result:** `void *`.

**Call shape:**

```lm2
seq\stb\stbds_arrgrowf(a := input_a; elemsize := input_elemsize; addlen := input_addlen; min_cap := input_min_cap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L812) · [stb_ds.h:534](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L534)


<a id="method-capi_6211526ca91c9657"></a>
## `stbds_hash_bytes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed` | `size_t` | Parameter of the source C declaration. |

```c
extern size_t stbds_hash_bytes ( void * p , size_t len , size_t seed )
```

these are the hash functions used internally if you want to test them or use them for other purposes

**Native result:** `size_t`.

**Call shape:**

```lm2
seq\stb\stbds_hash_bytes(p := input_p; len := input_len; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L517) · [stb_ds.h:518](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L518)


<a id="method-capi_bcca1658f75dc7f9"></a>
## `stbds_hash_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `char *` | Parameter of the source C declaration. |
| `seed` | `size_t` | Parameter of the source C declaration. |

```c
extern size_t stbds_hash_string ( char * str , size_t seed )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
seq\stb\stbds_hash_string(str := input_str; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L519)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54e384ec538dab20"></a>
## `stbds_hmdel_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |
| `elemsize` | `size_t` | Parameter of the source C declaration. |
| `key` | `const void *` | Parameter of the source C declaration. |
| `keysize` | `size_t` | Parameter of the source C declaration. |
| `keyoffset` | `size_t` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
extern void * stbds_hmdel_key ( void * a , size_t elemsize , const void * key , size_t keysize , size_t keyoffset , int mode )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\stb\stbds_hmdel_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; keyoffset := input_keyoffset; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L541)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e05defe3141c41e9"></a>
## `stbds_hmfree_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |
| `elemsize` | `size_t` | Parameter of the source C declaration. |

```c
extern void stbds_hmfree_func ( void * p , size_t elemsize )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\stb\stbds_hmfree_func(p := input_p; elemsize := input_elemsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:536](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L536)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f794267d886a135f"></a>
## `stbds_hmget_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |
| `elemsize` | `size_t` | Parameter of the source C declaration. |
| `key` | `const void *` | Parameter of the source C declaration. |
| `keysize` | `size_t` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
extern void * stbds_hmget_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\stb\stbds_hmget_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L537)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ddb6bd12218d75c"></a>
## `stbds_hmget_key_ts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |
| `elemsize` | `size_t` | Parameter of the source C declaration. |
| `key` | `const void *` | Parameter of the source C declaration. |
| `keysize` | `size_t` | Parameter of the source C declaration. |
| `temp` | `ptrdiff_t *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
extern void * stbds_hmget_key_ts ( void * a , size_t elemsize , const void * key , size_t keysize , ptrdiff_t * temp , int mode )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\stb\stbds_hmget_key_ts(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; temp := input_temp; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:538](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L538)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d091ee7573457a6"></a>
## `stbds_hminit_impl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |
| `elemsize` | `size_t` | Parameter of the source C declaration. |

```c
extern void * stbds_hminit_impl ( void * a , size_t elemsize )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\stb\stbds_hminit_impl(a := input_a; elemsize := input_elemsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:543](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L543)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f2a5c9bca062d35"></a>
## `stbds_hmput_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |
| `elemsize` | `size_t` | Parameter of the source C declaration. |

```c
extern void * stbds_hmput_default ( void * a , size_t elemsize )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\stb\stbds_hmput_default(a := input_a; elemsize := input_elemsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:539](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L539)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_657ae7af41d95dd2"></a>
## `stbds_hmput_key`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `void *` | Parameter of the source C declaration. |
| `elemsize` | `size_t` | Parameter of the source C declaration. |
| `key` | `const void *` | Parameter of the source C declaration. |
| `keysize` | `size_t` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
extern void * stbds_hmput_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\stb\stbds_hmput_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:540](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L540)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5bd3b03bb8fc2135"></a>
## `stbds_rand_seed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `seed` | `size_t` | Parameter of the source C declaration. |

```c
extern void stbds_rand_seed ( size_t seed )
```

for security against attackers, seed the library with a random number, at least time() but stronger is better

**Native result:** `void`.

**Call shape:**

```lm2
seq\stb\stbds_rand_seed(seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:514](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L514) · [stb_ds.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L515)


<a id="method-capi_1c0923d7e39681fe"></a>
## `stbds_shmode_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `elemsize` | `size_t` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
extern void * stbds_shmode_func ( size_t elemsize , int mode )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\stb\stbds_shmode_func(elemsize := input_elemsize; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:542](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L542)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0df1e39f82fde06"></a>
## `stbds_stralloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `stbds_string_arena *` | Parameter of the source C declaration. |
| `str` | `char *` | Parameter of the source C declaration. |

```c
extern char * stbds_stralloc ( stbds_string_arena * a , char * str )
```

**Native result:** `char *`.

**Call shape:**

```lm2
seq\stb\stbds_stralloc(a := input_a; str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L523)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_893096e1f030d522"></a>
## `stbds_strreset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `stbds_string_arena *` | Parameter of the source C declaration. |

```c
extern void stbds_strreset ( stbds_string_arena * a )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\stb\stbds_strreset(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L524)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_361fda3e73429a48"></a>
## `stbds_unit_tests`

### Arguments

No arguments.

```c
extern void stbds_unit_tests ( void )
```

have to #define STBDS_UNIT_TESTS to call this

**Native result:** `void`.

**Call shape:**

```lm2
seq\stb\stbds_unit_tests()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stb_ds.h:526](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L526) · [stb_ds.h:527](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L527)


<a id="method-capi_1a428404bb9918e3"></a>
## `stbhw_build_tileset_from_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ts` | `stbhw_tileset *` | Parameter of the source C declaration. |
| `pixels` | `unsigned char *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |

```c
STBHW_EXTERN int stbhw_build_tileset_from_image ( stbhw_tileset * ts , unsigned char * pixels , int stride_in_bytes , int w , int h )
```

build a tileset from an image that conforms to a template created by this library. (you allocate storage for stbhw_tileset and function fills it out; memory for individual tiles are malloc()ed). returns non-zero on success, 0 on error

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbhw_build_tileset_from_image(ts := input_ts; pixels := input_pixels; stride_in_bytes := input_stride_in_bytes; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_herringbone_wang_tile.h:179](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L179) · [stb_herringbone_wang_tile.h:183](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L183)


<a id="method-capi_88cde5c564e536f0"></a>
## `stbhw_free_tileset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ts` | `stbhw_tileset *` | Parameter of the source C declaration. |

```c
STBHW_EXTERN void stbhw_free_tileset ( stbhw_tileset * ts )
```

free a tileset built by stbhw_build_tileset_from_image

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbhw_free_tileset(ts := input_ts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_herringbone_wang_tile.h:186](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L186) · [stb_herringbone_wang_tile.h:187](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L187)


<a id="method-capi_8db19f06df79f425"></a>
## `stbhw_generate_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ts` | `stbhw_tileset *` | Parameter of the source C declaration. |
| `weighting` | `int * *` | Parameter of the source C declaration. |
| `pixels` | `unsigned char *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |

```c
STBHW_EXTERN int stbhw_generate_image ( stbhw_tileset * ts , int * * weighting , unsigned char * pixels , int stride_in_bytes , int w , int h )
```

generate a map that is w * h pixels (3-bytes each) returns non-zero on success, 0 on error not thread-safe (uses a global data structure to avoid memory management) weighting should be NULL, as non-NULL weighting is currently untested

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbhw_generate_image(ts := input_ts; weighting := input_weighting; pixels := input_pixels; stride_in_bytes := input_stride_in_bytes; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_herringbone_wang_tile.h:189](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L189) · [stb_herringbone_wang_tile.h:193](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L193)


<a id="method-capi_cacd7946fdd106cd"></a>
## `stbhw_get_last_error`

### Arguments

No arguments.

```c
STBHW_EXTERN const char * stbhw_get_last_error ( void )
```

returns description of last error produced by any function (not thread-safe)

**Native result:** `const char *`.

**Call shape:**

```lm2
image\stb\stbhw_get_last_error()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stb_herringbone_wang_tile.h:176](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L176) · [stb_herringbone_wang_tile.h:177](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L177)


<a id="method-capi_0853a51ca9ccf512"></a>
## `stbhw_get_template_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `stbhw_config *` | Parameter of the source C declaration. |
| `w` | `int *` | Parameter of the source C declaration. |
| `h` | `int *` | Parameter of the source C declaration. |

```c
STBHW_EXTERN void stbhw_get_template_size ( stbhw_config * c , int * w , int * h )
```

computes the size needed for the template image

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbhw_get_template_size(c := input_c; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_herringbone_wang_tile.h:247](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L247) · [stb_herringbone_wang_tile.h:248](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L248)


<a id="method-capi_d6e525df10f9f125"></a>
## `stbhw_make_template`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `stbhw_config *` | Parameter of the source C declaration. |
| `data` | `unsigned char *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `stride_in_bytes` | `int` | Parameter of the source C declaration. |

```c
STBHW_EXTERN int stbhw_make_template ( stbhw_config * c , unsigned char * data , int w , int h , int stride_in_bytes )
```

generates a template image, assuming data is 3*w*h bytes long, RGB format

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbhw_make_template(c := input_c; data := input_data; w := input_w; h := input_h; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_herringbone_wang_tile.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L250) · [stb_herringbone_wang_tile.h:251](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_herringbone_wang_tile.h#L251)


<a id="method-capi_0648a58f911d6bc7"></a>
## `stbi_convert_iphone_png_to_rgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb ( int flag_true_if_should_convert )
```

indicate whether we should process iphone images back to canonical format, or just pass them through "as-is"

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb(flag_true_if_should_convert := input_flag_true_if_should_convert)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:577](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L577) · [stb_image.h:579](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579)


<a id="method-capi_69a41aa08169ad1b"></a>
## `stbi_convert_iphone_png_to_rgb_thread`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flag_true_if_should_convert` | `int` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_convert_iphone_png_to_rgb_thread ( int flag_true_if_should_convert )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_convert_iphone_png_to_rgb_thread(flag_true_if_should_convert := input_flag_true_if_should_convert)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:588](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_da7cb34b0f3634d0"></a>
## `stbi_convert_wchar_to_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `char *` | Parameter of the source C declaration. |
| `bufferlen` | `size_t` | Parameter of the source C declaration. |
| `input` | `const wchar_t *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_convert_wchar_to_utf8(buffer := input_buffer; bufferlen := input_bufferlen; input := input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:479](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9faf0fed717456d1"></a>
## `stbi_failure_reason`

### Arguments

No arguments.

```c
STBIDEF const char * stbi_failure_reason ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
image\stb\stbi_failure_reason()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stb_image.h:530](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L530)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07b5de06ebbabf2a"></a>
## `stbi_flip_vertically_on_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flip_boolean` | `int` | Parameter of the source C declaration. |

```c
STBIWDEF void stbi_flip_vertically_on_write ( int flip_boolean )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_flip_vertically_on_write(flip_boolean := input_flip_boolean)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:227](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L227)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1abc6016d0def3c"></a>
## `stbi_hdr_to_ldr_gamma`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gamma` | `float` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_hdr_to_ldr_gamma ( float gamma )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_hdr_to_ldr_gamma(gamma := input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:510](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0017123b4dd58aa7"></a>
## `stbi_hdr_to_ldr_scale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `scale` | `float` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_hdr_to_ldr_scale ( float scale )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_hdr_to_ldr_scale(scale := input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:511](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L511)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9f0f827715e7044d"></a>
## `stbi_image_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `retval_from_stbi_load` | `void *` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_image_free ( void * retval_from_stbi_load )
```

free the loaded image -- this is just free()

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_image_free(retval_from_stbi_load := input_retval_from_stbi_load)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L532) · [stb_image.h:533](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L533)


<a id="method-capi_924ba7fe92dcc409"></a>
## `stbi_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `comp` | `int *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_info ( char const * filename , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_info(filename := input_filename; x := input_x; y := input_y; comp := input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:564](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L564)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ffb8d0cef572122"></a>
## `stbi_info2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |

```c
STBIDEF stbi_info_res stbi_info2 ( char const * filename )
```

**Native result:** `stbi_info_res`.

**Call shape:**

```lm2
image\stb\stbi_info2(filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L553)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed6f87da2f145640"></a>
## `stbi_info2_from_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
STBIDEF stbi_info_res stbi_info2_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `stbi_info_res`.

**Call shape:**

```lm2
image\stb\stbi_info2_from_callbacks(clbk := input_clbk; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:550](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L550)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0965de590fb48fb2"></a>
## `stbi_info2_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | Parameter of the source C declaration. |

```c
STBIDEF stbi_info_res stbi_info2_from_file ( FILE * f )
```

**Native result:** `stbi_info_res`.

**Call shape:**

```lm2
image\stb\stbi_info2_from_file(f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:554](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L554)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_208e4a6c1cac3d19"></a>
## `stbi_info2_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `stbi_uc const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_info_res stbi_info2_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `stbi_info_res`.

**Call shape:**

```lm2
image\stb\stbi_info2_from_memory(buffer := input_buffer; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L549)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c7079c3f82437d7"></a>
## `stbi_info_from_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `comp` | `int *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_info_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_info_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; comp := input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:559](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L559)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70315afc7cd80d80"></a>
## `stbi_info_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `comp` | `int *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_info_from_file ( FILE * f , int * x , int * y , int * comp )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_info_from_file(f := input_f; x := input_x; y := input_y; comp := input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:565](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L565)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12797a4bed6a8c3c"></a>
## `stbi_info_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `stbi_uc const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `comp` | `int *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_info_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * comp )
```

get image dimensions & components without fully decoding (old api)

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_info_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; comp := input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:557](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L557) · [stb_image.h:558](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L558)


<a id="method-capi_3889ece2565c1dea"></a>
## `stbi_is_16_bit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_is_16_bit ( char const * filename )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_is_16_bit(filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:566](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L566)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d373e22fe50229ee"></a>
## `stbi_is_16_bit_from_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_is_16_bit_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_is_16_bit_from_callbacks(clbk := input_clbk; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:561](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L561)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6360e5466c592f45"></a>
## `stbi_is_16_bit_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_is_16_bit_from_file ( FILE * f )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_is_16_bit_from_file(f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:567](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L567)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8bff1819179428f3"></a>
## `stbi_is_16_bit_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `stbi_uc const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_is_16_bit_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_is_16_bit_from_memory(buffer := input_buffer; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:560](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L560)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5957a98128561320"></a>
## `stbi_is_hdr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_is_hdr ( char const * filename )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_is_hdr(filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L523)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b9b91bed27dff0c"></a>
## `stbi_is_hdr_from_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_is_hdr_from_callbacks ( stbi_io_callbacks const * clbk , void * user )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_is_hdr_from_callbacks(clbk := input_clbk; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L520)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aab5484293591037"></a>
## `stbi_is_hdr_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_is_hdr_from_file ( FILE * f )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_is_hdr_from_file(f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L524)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b38869fa315f23e"></a>
## `stbi_is_hdr_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `stbi_uc const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_is_hdr_from_memory ( stbi_uc const * buffer , int len )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_is_hdr_from_memory(buffer := input_buffer; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:521](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L521)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e788f47e5c5540ce"></a>
## `stbi_ldr_to_hdr_gamma`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gamma` | `float` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_ldr_to_hdr_gamma ( float gamma )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_ldr_to_hdr_gamma(gamma := input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73d10a9ddf44a605"></a>
## `stbi_ldr_to_hdr_scale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `scale` | `float` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_ldr_to_hdr_scale ( float scale )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_ldr_to_hdr_scale(scale := input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L516)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef4d228ee73a8300"></a>
## `stbi_load`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_uc * stbi_load ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Call shape:**

```lm2
image\stb\stbi_load(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:469](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L469)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3d1c88d30a1d8ac"></a>
## `stbi_load_16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_us * stbi_load_16 ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Call shape:**

```lm2
image\stb\stbi_load_16(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:491](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L491)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52b404e7dfec095c"></a>
## `stbi_load_16_from_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_us * stbi_load_16_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Call shape:**

```lm2
image\stb\stbi_load_16_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:488](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L488)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a22a48a124f22b0"></a>
## `stbi_load_16_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `stbi_uc const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_us * stbi_load_16_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

16-bits-per-channel interface

**Native result:** `stbi_us *`.

**Call shape:**

```lm2
image\stb\stbi_load_16_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:482](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L482) · [stb_image.h:487](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L487)


<a id="method-capi_63f4398042afd023"></a>
## `stbi_load_from_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_uc * stbi_load_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Call shape:**

```lm2
image\stb\stbi_load_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L466)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89715e7a5d12f9cc"></a>
## `stbi_load_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_uc * stbi_load_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_uc *`.

**Call shape:**

```lm2
image\stb\stbi_load_from_file(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93e91ba8166864dd"></a>
## `stbi_load_from_file_16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_us * stbi_load_from_file_16 ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `stbi_us *`.

**Call shape:**

```lm2
image\stb\stbi_load_from_file_16(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L492)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_063ce5573bf961ee"></a>
## `stbi_load_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `stbi_uc const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_uc * stbi_load_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

8-bits-per-channel interface

**Native result:** `stbi_uc *`.

**Call shape:**

```lm2
image\stb\stbi_load_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:460](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L460) · [stb_image.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L465)


<a id="method-capi_b5b10c442ca2b571"></a>
## `stbi_load_gif_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `stbi_uc const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `delays` | `int * *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `z` | `int *` | Parameter of the source C declaration. |
| `comp` | `int *` | Parameter of the source C declaration. |
| `req_comp` | `int` | Parameter of the source C declaration. |

```c
STBIDEF stbi_uc * stbi_load_gif_from_memory ( stbi_uc const * buffer , int len , int * * delays , int * x , int * y , int * z , int * comp , int req_comp )
```

for stbi_load_from_file, file pointer is left pointing immediately after image

**Native result:** `stbi_uc *`.

**Call shape:**

```lm2
image\stb\stbi_load_gif_from_memory(buffer := input_buffer; len := input_len; delays := input_delays; x := input_x; y := input_y; z := input_z; comp := input_comp; req_comp := input_req_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L471) · [stb_image.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L475)


<a id="method-capi_e47d197b591ac2dc"></a>
## `stbi_loadf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF float * stbi_loadf ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Call shape:**

```lm2
image\stb\stbi_loadf(filename := input_filename; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:504](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L504)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_16e530e2fafb691d"></a>
## `stbi_loadf_from_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `clbk` | `stbi_io_callbacks const *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF float * stbi_loadf_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Call shape:**

```lm2
image\stb\stbi_loadf_from_callbacks(clbk := input_clbk; user := input_user; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L501)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e39fc20fea207ce"></a>
## `stbi_loadf_from_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `FILE *` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF float * stbi_loadf_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )
```

**Native result:** `float *`.

**Call shape:**

```lm2
image\stb\stbi_loadf_from_file(f := input_f; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L505)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ecb151984dd9342"></a>
## `stbi_loadf_from_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `stbi_uc const *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `x` | `int *` | Parameter of the source C declaration. |
| `y` | `int *` | Parameter of the source C declaration. |
| `channels_in_file` | `int *` | Parameter of the source C declaration. |
| `desired_channels` | `int` | Parameter of the source C declaration. |

```c
STBIDEF float * stbi_loadf_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )
```

/////////////////////////////////

float-per-channel interface

**Native result:** `float *`.

**Call shape:**

```lm2
image\stb\stbi_loadf_from_memory(buffer := input_buffer; len := input_len; x := input_x; y := input_y; channels_in_file := input_channels_in_file; desired_channels := input_desired_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:495](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L495) · [stb_image.h:500](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L500)


<a id="method-capi_f6a8bf57c199493f"></a>
## `stbi_set_flip_vertically_on_load`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_set_flip_vertically_on_load ( int flag_true_if_should_flip )
```

flip the image vertically, so the first pixel in the output array is the bottom left

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_set_flip_vertically_on_load(flag_true_if_should_flip := input_flag_true_if_should_flip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:581](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L581) · [stb_image.h:582](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L582)


<a id="method-capi_8aaf4d9f0d959019"></a>
## `stbi_set_flip_vertically_on_load_thread`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flag_true_if_should_flip` | `int` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_set_flip_vertically_on_load_thread ( int flag_true_if_should_flip )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_set_flip_vertically_on_load_thread(flag_true_if_should_flip := input_flag_true_if_should_flip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:589](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L589)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe812cfdf83974c7"></a>
## `stbi_set_unpremultiply_on_load`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_set_unpremultiply_on_load ( int flag_true_if_should_unpremultiply )
```

for image formats that explicitly notate that they have premultiplied alpha, we just return the colors as stored in the file. set this flag to force unpremultiplication. results are undefined if the unpremultiply overflow.

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_set_unpremultiply_on_load(flag_true_if_should_unpremultiply := input_flag_true_if_should_unpremultiply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:572](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L572) · [stb_image.h:575](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L575)


<a id="method-capi_ef438d1748b09964"></a>
## `stbi_set_unpremultiply_on_load_thread`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flag_true_if_should_unpremultiply` | `int` | Parameter of the source C declaration. |

```c
STBIDEF void stbi_set_unpremultiply_on_load_thread ( int flag_true_if_should_unpremultiply )
```

as above, but only applies to images loaded on the thread that calls the function this function is only available if your compiler supports thread-local variables; calling it will fail to link if your compiler doesn't

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbi_set_unpremultiply_on_load_thread(flag_true_if_should_unpremultiply := input_flag_true_if_should_unpremultiply)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:584](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L584) · [stb_image.h:587](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L587)


<a id="method-capi_e7dac00cd0de75cd"></a>
## `stbi_write_bmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_bmp ( char const * filename , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_bmp(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:199](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L199)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe87935f800455ea"></a>
## `stbi_write_bmp_strided`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_bmp_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_bmp_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:204](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L204)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_196ddfa85b99d7ce"></a>
## `stbi_write_bmp_strided_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_bmp_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_bmp_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:222](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L222)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_135b6d9467943518"></a>
## `stbi_write_bmp_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_bmp_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_bmp_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:217](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3abea94ea4efe8b4"></a>
## `stbi_write_hdr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const float *` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_hdr ( char const * filename , int w , int h , int comp , const float * data )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_hdr(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:201](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L201)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2150fc436d2c35e5"></a>
## `stbi_write_hdr_strided`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const float *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_hdr_strided ( char const * filename , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_hdr_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:206](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L206)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_168e7d846adbfff3"></a>
## `stbi_write_hdr_strided_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const float *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_hdr_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_hdr_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:224](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L224)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_10df3bd1855df4b9"></a>
## `stbi_write_hdr_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const float *` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_hdr_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_hdr_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:219](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L219)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ce20466e35d80b5"></a>
## `stbi_write_jpg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `quality` | `int` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_jpg ( char const * filename , int x , int y , int comp , const void * data , int quality )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_jpg(filename := input_filename; x := input_x; y := input_y; comp := input_comp; data := input_data; quality := input_quality)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:202](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L202)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51941b5f51f8bb98"></a>
## `stbi_write_jpg_strided`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |
| `quality` | `int` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_jpg_strided ( char const * filename , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_jpg_strided(filename := input_filename; x := input_x; y := input_y; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes; quality := input_quality)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:207](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L207)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a74df54f1ea5e88f"></a>
## `stbi_write_jpg_strided_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |
| `quality` | `int` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_jpg_strided_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_jpg_strided_to_func(func := input_func; context := input_context; x := input_x; y := input_y; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes; quality := input_quality)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:225](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L225)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0882fbcc24af6f94"></a>
## `stbi_write_jpg_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `quality` | `int` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_jpg_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , int quality )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_jpg_to_func(func := input_func; context := input_context; x := input_x; y := input_y; comp := input_comp; data := input_data; quality := input_quality)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:220](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L220)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_76cc157f49b4c6ed"></a>
## `stbi_write_png`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_png ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_png(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:198](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L198)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd058da881dd03c8"></a>
## `stbi_write_png_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_png_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_png_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:216](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0148f501eb511ee9"></a>
## `stbi_write_tga`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_tga ( char const * filename , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_tga(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L200)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f0fb5a827958057"></a>
## `stbi_write_tga_strided`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char const *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_tga_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_tga_strided(filename := input_filename; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:205](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ab832acd61d92df"></a>
## `stbi_write_tga_strided_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `stride_in_bytes` | `ptrdiff_t` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_tga_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_tga_strided_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data; stride_in_bytes := input_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:223](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d19eab730276fe09"></a>
## `stbi_write_tga_to_func`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `stbi_write_func *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `comp` | `int` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |

```c
STBIWDEF int stbi_write_tga_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_write_tga_to_func(func := input_func; context := input_context; w := input_w; h := input_h; comp := input_comp; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:218](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L218)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a9e633ae3dc3039a"></a>
## `stbi_zlib_decode_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obuffer` | `char *` | Parameter of the source C declaration. |
| `olen` | `int` | Parameter of the source C declaration. |
| `ibuffer` | `const char *` | Parameter of the source C declaration. |
| `ilen` | `int` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_zlib_decode_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_zlib_decode_buffer(obuffer := input_obuffer; olen := input_olen; ibuffer := input_ibuffer; ilen := input_ilen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:596](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L596)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6769853cc17a587f"></a>
## `stbi_zlib_decode_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `outlen` | `int *` | Parameter of the source C declaration. |

```c
STBIDEF char * stbi_zlib_decode_malloc ( const char * buffer , int len , int * outlen )
```

**Native result:** `char *`.

**Call shape:**

```lm2
image\stb\stbi_zlib_decode_malloc(buffer := input_buffer; len := input_len; outlen := input_outlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:595](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L595)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea955e0063a4c42e"></a>
## `stbi_zlib_decode_malloc_guesssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `initial_size` | `int` | Parameter of the source C declaration. |
| `outlen` | `int *` | Parameter of the source C declaration. |

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize ( const char * buffer , int len , int initial_size , int * outlen )
```

ZLIB client - used by PNG, available for other purposes

**Native result:** `char *`.

**Call shape:**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize(buffer := input_buffer; len := input_len; initial_size := input_initial_size; outlen := input_outlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:591](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L591) · [stb_image.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L593)


<a id="method-capi_c66a0c5218e9642b"></a>
## `stbi_zlib_decode_malloc_guesssize_headerflag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `initial_size` | `int` | Parameter of the source C declaration. |
| `outlen` | `int *` | Parameter of the source C declaration. |
| `parse_header` | `int` | Parameter of the source C declaration. |

```c
STBIDEF char * stbi_zlib_decode_malloc_guesssize_headerflag ( const char * buffer , int len , int initial_size , int * outlen , int parse_header )
```

**Native result:** `char *`.

**Call shape:**

```lm2
image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(buffer := input_buffer; len := input_len; initial_size := input_initial_size; outlen := input_outlen; parse_header := input_parse_header)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:594](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L594)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8762bef6a229dccd"></a>
## `stbi_zlib_decode_noheader_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obuffer` | `char *` | Parameter of the source C declaration. |
| `olen` | `int` | Parameter of the source C declaration. |
| `ibuffer` | `const char *` | Parameter of the source C declaration. |
| `ilen` | `int` | Parameter of the source C declaration. |

```c
STBIDEF int stbi_zlib_decode_noheader_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbi_zlib_decode_noheader_buffer(obuffer := input_obuffer; olen := input_olen; ibuffer := input_ibuffer; ilen := input_ilen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:599](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L599)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9689ef6f7256d9e"></a>
## `stbi_zlib_decode_noheader_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `outlen` | `int *` | Parameter of the source C declaration. |

```c
STBIDEF char * stbi_zlib_decode_noheader_malloc ( const char * buffer , int len , int * outlen )
```

**Native result:** `char *`.

**Call shape:**

```lm2
image\stb\stbi_zlib_decode_noheader_malloc(buffer := input_buffer; len := input_len; outlen := input_outlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image.h:598](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L598)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3af6b0963c29cc16"></a>
## `stbir_build_samplers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_build_samplers ( STBIR_RESIZE * resize )
```

===============================================================

===============================================================
You can call build_samplers to prebuild all the internal data we need to resample.
Then, if you call resize_extended many times with the same resize, you only pay the
cost once.
If you do call build_samplers, you MUST call free_samplers eventually.
--------------------------------

This builds the samplers and does one allocation

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_build_samplers(resize := input_resize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:746](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L746) · [stb_image_resize2.h:757](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L757)


<a id="method-capi_0153428a8ff2c4e0"></a>
## `stbir_build_samplers_with_splits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `try_splits` | `int` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_build_samplers_with_splits ( STBIR_RESIZE * resize , int try_splits )
```

=============================================================== Use these functions for multithreading. 1) You call stbir_build_samplers_with_splits first on the main thread 2) Then stbir_resize_extended_split on each thread 3) stbir_free_samplers when done on the main thread --------------------------------

This will build samplers for threading.
You can pass in the number of threads you'd like to use (try_splits).
It returns the number of splits (threads) that you can call it with.
It might be less: when the image can't be split up that many ways, or when
the build's estimate says more threads wouldn't help.

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_build_samplers_with_splits(resize := input_resize; try_splits := input_try_splits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:768](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L768) · [stb_image_resize2.h:781](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L781)


<a id="method-capi_4aef9a118ed58a70"></a>
## `stbir_free_samplers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_free_samplers ( STBIR_RESIZE * resize )
```

You MUST call this, if you call stbir_build_samplers or stbir_build_samplers_with_splits

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_free_samplers(resize := input_resize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:759](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L759) · [stb_image_resize2.h:760](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L760)


<a id="method-capi_b014bfb1105a2983"></a>
## `stbir_resize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input_pixels` | `const void *` | Parameter of the source C declaration. |
| `input_w` | `int` | Parameter of the source C declaration. |
| `input_h` | `int` | Parameter of the source C declaration. |
| `input_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `output_pixels` | `void *` | Parameter of the source C declaration. |
| `output_w` | `int` | Parameter of the source C declaration. |
| `output_h` | `int` | Parameter of the source C declaration. |
| `output_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `pixel_layout` | `stbir_pixel_layout` | Parameter of the source C declaration. |
| `data_type` | `stbir_datatype` | Parameter of the source C declaration. |
| `edge` | `stbir_edge` | Parameter of the source C declaration. |
| `filter` | `stbir_filter` | Parameter of the source C declaration. |

```c
STBIRDEF void * stbir_resize ( const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type , stbir_edge edge , stbir_filter filter )
```

medium api

**Native result:** `void *`.

**Call shape:**

```lm2
image\stb\stbir_resize(input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_layout := input_pixel_layout; data_type := input_data_type; edge := input_edge; filter := input_filter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:601](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L601) · [stb_image_resize2.h:602](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L602)


<a id="method-capi_1188ed2139a37eec"></a>
## `stbir_resize_build_profile_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_info` | `STBIR_PROFILE_INFO *` | Parameter of the source C declaration. |
| `resize` | `STBIR_RESIZE const *` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_resize_build_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

use after calling stbir_resize_extended (or stbir_build_samplers or stbir_build_samplers_with_splits)

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_resize_build_profile_info(out_info := input_out_info; resize := input_resize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L875) · [stb_image_resize2.h:876](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L876)


<a id="method-capi_e256e4651278c9a2"></a>
## `stbir_resize_extended`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_resize_extended ( STBIR_RESIZE * resize )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_resize_extended(resize := input_resize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:765](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L765)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_815bd6999038b718"></a>
## `stbir_resize_extended_profile_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_info` | `STBIR_PROFILE_INFO *` | Parameter of the source C declaration. |
| `resize` | `STBIR_RESIZE const *` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_resize_extended_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )
```

use after calling stbir_resize_extended

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_resize_extended_profile_info(out_info := input_out_info; resize := input_resize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L878) · [stb_image_resize2.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L879)


<a id="method-capi_03897341e6f0702f"></a>
## `stbir_resize_extended_split`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `split_start` | `int` | Parameter of the source C declaration. |
| `split_count` | `int` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_resize_extended_split ( STBIR_RESIZE * resize , int split_start , int split_count )
```

This function does a split of the resizing (you call this fuction for each split, on multiple threads). A split is a piece of the output resize pixel space.

Note that you MUST call stbir_build_samplers_with_splits before stbir_resize_extended_split!

Usually, you will always call stbir_resize_extended_split with split_start as the thread_index
and "1" for the split_count.
But, if you have a weird situation where you MIGHT want 8 threads, but sometimes
only 4 threads, you can use 0,2,4,6 for the split_start's and use "2" for the
split_count each time to turn in into a 4 thread resize. (This is unusual).

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_resize_extended_split(resize := input_resize; split_start := input_split_start; split_count := input_split_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:783](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L783) · [stb_image_resize2.h:794](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L794)


<a id="method-capi_ff6fed144300de9e"></a>
## `stbir_resize_float_linear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input_pixels` | `const float *` | Parameter of the source C declaration. |
| `input_w` | `int` | Parameter of the source C declaration. |
| `input_h` | `int` | Parameter of the source C declaration. |
| `input_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `output_pixels` | `float *` | Parameter of the source C declaration. |
| `output_w` | `int` | Parameter of the source C declaration. |
| `output_h` | `int` | Parameter of the source C declaration. |
| `output_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `pixel_type` | `stbir_pixel_layout` | Parameter of the source C declaration. |

```c
STBIRDEF float * stbir_resize_float_linear ( const float * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , float * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Native result:** `float *`.

**Call shape:**

```lm2
image\stb\stbir_resize_float_linear(input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_type := input_pixel_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L549)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1fe61da615a9aed5"></a>
## `stbir_resize_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `input_pixels` | `const void *` | Parameter of the source C declaration. |
| `input_w` | `int` | Parameter of the source C declaration. |
| `input_h` | `int` | Parameter of the source C declaration. |
| `input_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `output_pixels` | `void *` | Parameter of the source C declaration. |
| `output_w` | `int` | Parameter of the source C declaration. |
| `output_h` | `int` | Parameter of the source C declaration. |
| `output_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `pixel_layout` | `stbir_pixel_layout` | Parameter of the source C declaration. |
| `data_type` | `stbir_datatype` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_resize_init ( STBIR_RESIZE * resize , const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type )
```

extended complexity api

First off, you must ALWAYS call stbir_resize_init on your resize structure before any of the other calls!

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_resize_init(resize := input_resize; input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_layout := input_pixel_layout; data_type := input_data_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:684](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L684) · [stb_image_resize2.h:688](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L688)


<a id="method-capi_8fb79974020cb91d"></a>
## `stbir_resize_split_profile_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out_info` | `STBIR_PROFILE_INFO *` | Parameter of the source C declaration. |
| `resize` | `STBIR_RESIZE const *` | Parameter of the source C declaration. |
| `split_start` | `int` | Parameter of the source C declaration. |
| `split_num` | `int` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_resize_split_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize , int split_start , int split_num )
```

use after calling stbir_resize_extended_split

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_resize_split_profile_info(out_info := input_out_info; resize := input_resize; split_start := input_split_start; split_num := input_split_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:881](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L881) · [stb_image_resize2.h:882](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L882)


<a id="method-capi_1819c98f201f7a77"></a>
## `stbir_resize_uint8_linear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input_pixels` | `const unsigned char *` | Parameter of the source C declaration. |
| `input_w` | `int` | Parameter of the source C declaration. |
| `input_h` | `int` | Parameter of the source C declaration. |
| `input_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `output_pixels` | `unsigned char *` | Parameter of the source C declaration. |
| `output_w` | `int` | Parameter of the source C declaration. |
| `output_h` | `int` | Parameter of the source C declaration. |
| `output_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `pixel_type` | `stbir_pixel_layout` | Parameter of the source C declaration. |

```c
STBIRDEF unsigned char * stbir_resize_uint8_linear ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
image\stb\stbir_resize_uint8_linear(input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_type := input_pixel_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:545](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L545)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d54da49d518a8c2"></a>
## `stbir_resize_uint8_srgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input_pixels` | `const unsigned char *` | Parameter of the source C declaration. |
| `input_w` | `int` | Parameter of the source C declaration. |
| `input_h` | `int` | Parameter of the source C declaration. |
| `input_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `output_pixels` | `unsigned char *` | Parameter of the source C declaration. |
| `output_w` | `int` | Parameter of the source C declaration. |
| `output_h` | `int` | Parameter of the source C declaration. |
| `output_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `pixel_type` | `stbir_pixel_layout` | Parameter of the source C declaration. |

```c
STBIRDEF unsigned char * stbir_resize_uint8_srgb ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )
```

=============================================================== Simple-complexity API

If output_pixels is NULL (0), then we will allocate the buffer and return it to you.
--------------------------------

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
image\stb\stbir_resize_uint8_srgb(input_pixels := input_input_pixels; input_w := input_input_w; input_h := input_input_h; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_w := input_output_w; output_h := input_output_h; output_stride_in_bytes := input_output_stride_in_bytes; pixel_type := input_pixel_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L535) · [stb_image_resize2.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L541)


<a id="method-capi_08200c0bdf2b84ca"></a>
## `stbir_set_buffer_ptrs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `input_pixels` | `const void *` | Parameter of the source C declaration. |
| `input_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |
| `output_pixels` | `void *` | Parameter of the source C declaration. |
| `output_stride_in_bytes` | `stbir_int64` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_set_buffer_ptrs ( STBIR_RESIZE * resize , const void * input_pixels , stbir_int64 input_stride_in_bytes , void * output_pixels , stbir_int64 output_stride_in_bytes )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_set_buffer_ptrs(resize := input_resize; input_pixels := input_input_pixels; input_stride_in_bytes := input_input_stride_in_bytes; output_pixels := input_output_pixels; output_stride_in_bytes := input_output_stride_in_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:700](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L700)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a51dff097f65b289"></a>
## `stbir_set_datatypes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `input_type` | `stbir_datatype` | Parameter of the source C declaration. |
| `output_type` | `stbir_datatype` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_set_datatypes ( STBIR_RESIZE * resize , stbir_datatype input_type , stbir_datatype output_type )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_set_datatypes(resize := input_resize; input_type := input_input_type; output_type := input_output_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:697](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L697)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a507970306830b55"></a>
## `stbir_set_edgemodes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `horizontal_edge` | `stbir_edge` | Parameter of the source C declaration. |
| `vertical_edge` | `stbir_edge` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_edgemodes ( STBIR_RESIZE * resize , stbir_edge horizontal_edge , stbir_edge vertical_edge )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_edgemodes(resize := input_resize; horizontal_edge := input_horizontal_edge; vertical_edge := input_vertical_edge)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:710](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L710)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_807d4f994d675e39"></a>
## `stbir_set_filter_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `horizontal_filter` | `stbir__kernel_callback *` | Parameter of the source C declaration. |
| `horizontal_support` | `stbir__support_callback *` | Parameter of the source C declaration. |
| `vertical_filter` | `stbir__kernel_callback *` | Parameter of the source C declaration. |
| `vertical_support` | `stbir__support_callback *` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_filter_callbacks ( STBIR_RESIZE * resize , stbir__kernel_callback * horizontal_filter , stbir__support_callback * horizontal_support , stbir__kernel_callback * vertical_filter , stbir__support_callback * vertical_support )
```

Old version of the filter callbacks (for backwards compatibility) - please use stbir_set_filter_callbacks_new for new code.

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_filter_callbacks(resize := input_resize; horizontal_filter := input_horizontal_filter; horizontal_support := input_horizontal_support; vertical_filter := input_vertical_filter; vertical_support := input_vertical_support)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:734](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L734) · [stb_image_resize2.h:735](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L735)


<a id="method-capi_dcf819341bbba78a"></a>
## `stbir_set_filter_callbacks_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `horizontal_filter` | `stbir__kernel_callback_new *` | Parameter of the source C declaration. |
| `horizontal_support` | `stbir__support_callback_new *` | Parameter of the source C declaration. |
| `horizontal_radius` | `stbir__radius_callback_new *` | Parameter of the source C declaration. |
| `vertical_filter` | `stbir__kernel_callback_new *` | Parameter of the source C declaration. |
| `vertical_support` | `stbir__support_callback_new *` | Parameter of the source C declaration. |
| `vertical_radius` | `stbir__radius_callback_new *` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_filter_callbacks_new ( STBIR_RESIZE * resize , stbir__kernel_callback_new * horizontal_filter , stbir__support_callback_new * horizontal_support , stbir__radius_callback_new * horizontal_radius , stbir__kernel_callback_new * vertical_filter , stbir__support_callback_new * vertical_support , stbir__radius_callback_new * vertical_radius )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_filter_callbacks_new(resize := input_resize; horizontal_filter := input_horizontal_filter; horizontal_support := input_horizontal_support; horizontal_radius := input_horizontal_radius; vertical_filter := input_vertical_filter; vertical_support := input_vertical_support; vertical_radius := input_vertical_radius)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:732](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L732)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d5f73500c85f6c54"></a>
## `stbir_set_filters`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `horizontal_filter` | `stbir_filter` | Parameter of the source C declaration. |
| `vertical_filter` | `stbir_filter` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_filters ( STBIR_RESIZE * resize , stbir_filter horizontal_filter , stbir_filter vertical_filter )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_filters(resize := input_resize; horizontal_filter := input_horizontal_filter; vertical_filter := input_vertical_filter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:712](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L712)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8fd8a9c6520e220"></a>
## `stbir_set_input_subrect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `s0` | `stbir_real` | Parameter of the source C declaration. |
| `t0` | `stbir_real` | Parameter of the source C declaration. |
| `s1` | `stbir_real` | Parameter of the source C declaration. |
| `t1` | `stbir_real` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_input_subrect ( STBIR_RESIZE * resize , stbir_real s0 , stbir_real t0 , stbir_real s1 , stbir_real t1 )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_input_subrect(resize := input_resize; s0 := input_s0; t0 := input_t0; s1 := input_s1; t1 := input_t1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L738)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_763d5770bb2dd361"></a>
## `stbir_set_non_pm_alpha_speed_over_quality`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `non_pma_alpha_speed_over_quality` | `int` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_non_pm_alpha_speed_over_quality ( STBIR_RESIZE * resize , int non_pma_alpha_speed_over_quality )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_non_pm_alpha_speed_over_quality(resize := input_resize; non_pma_alpha_speed_over_quality := input_non_pma_alpha_speed_over_quality)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:745](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L745)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4aeb4be2ab780d7c"></a>
## `stbir_set_output_pixel_subrect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `subx` | `int` | Parameter of the source C declaration. |
| `suby` | `int` | Parameter of the source C declaration. |
| `subw` | `int` | Parameter of the source C declaration. |
| `subh` | `int` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_output_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_output_pixel_subrect(resize := input_resize; subx := input_subx; suby := input_suby; subw := input_subw; subh := input_subh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:739](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L739)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9be0ea0f30ac903e"></a>
## `stbir_set_pixel_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `input_cb` | `stbir_input_callback *` | Parameter of the source C declaration. |
| `output_cb` | `stbir_output_callback *` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_set_pixel_callbacks ( STBIR_RESIZE * resize , stbir_input_callback * input_cb , stbir_output_callback * output_cb )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_set_pixel_callbacks(resize := input_resize; input_cb := input_input_cb; output_cb := input_output_cb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:698](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L698)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f73351b628826de0"></a>
## `stbir_set_pixel_layouts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `input_pixel_layout` | `stbir_pixel_layout` | Parameter of the source C declaration. |
| `output_pixel_layout` | `stbir_pixel_layout` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_pixel_layouts ( STBIR_RESIZE * resize , stbir_pixel_layout input_pixel_layout , stbir_pixel_layout output_pixel_layout )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_pixel_layouts(resize := input_resize; input_pixel_layout := input_input_pixel_layout; output_pixel_layout := input_output_pixel_layout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:709](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L709)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99465efdbabc57e8"></a>
## `stbir_set_pixel_subrect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `subx` | `int` | Parameter of the source C declaration. |
| `suby` | `int` | Parameter of the source C declaration. |
| `subw` | `int` | Parameter of the source C declaration. |
| `subh` | `int` | Parameter of the source C declaration. |

```c
STBIRDEF int stbir_set_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbir_set_pixel_subrect(resize := input_resize; subx := input_subx; suby := input_suby; subw := input_subw; subh := input_subh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L737)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd86b3d562392281"></a>
## `stbir_set_user_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `resize` | `STBIR_RESIZE *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
STBIRDEF void stbir_set_user_data ( STBIR_RESIZE * resize , void * user_data )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbir_set_user_data(resize := input_resize; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_resize2.h:699](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L699)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75c40c0af4d9dd45"></a>
## `stbiw_convert_wchar_to_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `char *` | Parameter of the source C declaration. |
| `bufferlen` | `size_t` | Parameter of the source C declaration. |
| `input` | `const wchar_t *` | Parameter of the source C declaration. |

```c
STBIWDEF int stbiw_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbiw_convert_wchar_to_utf8(buffer := input_buffer; bufferlen := input_bufferlen; input := input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_image_write.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_write.h#L210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ef482fd5e940770"></a>
## `stbrp_init_target`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `context` | `stbrp_context *` | Parameter of the source C declaration. |
| `width` | `int` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |
| `nodes` | `stbrp_node *` | Parameter of the source C declaration. |
| `num_nodes` | `int` | Parameter of the source C declaration. |

```c
STBRP_DEF void stbrp_init_target ( stbrp_context * context , int width , int height , stbrp_node * nodes , int num_nodes )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbrp_init_target(context := input_context; width := input_width; height := input_height; nodes := input_nodes; num_nodes := input_num_nodes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_rect_pack.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7089a08a9068cff7"></a>
## `stbrp_pack_rects`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `context` | `stbrp_context *` | Parameter of the source C declaration. |
| `rects` | `stbrp_rect *` | Parameter of the source C declaration. |
| `num_rects` | `int` | Parameter of the source C declaration. |

```c
STBRP_DEF int stbrp_pack_rects ( stbrp_context * context , stbrp_rect * rects , int num_rects )
```

Mostly for internal use, but this is the maximum supported coordinate value.

**Native result:** `int`.

**Call shape:**

```lm2
image\stb\stbrp_pack_rects(context := input_context; rects := input_rects; num_rects := input_num_rects)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_rect_pack.h:89](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L89) · [stb_rect_pack.h:91](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L91)


<a id="method-capi_cc91fb9034ef88a5"></a>
## `stbrp_setup_allow_out_of_mem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `context` | `stbrp_context *` | Parameter of the source C declaration. |
| `allow_out_of_mem` | `int` | Parameter of the source C declaration. |

```c
STBRP_DEF void stbrp_setup_allow_out_of_mem ( stbrp_context * context , int allow_out_of_mem )
```

Initialize a rectangle packer to: pack a rectangle that is 'width' by 'height' in dimensions using temporary storage provided by the array 'nodes', which is 'num_nodes' long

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

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbrp_setup_allow_out_of_mem(context := input_context; allow_out_of_mem := input_allow_out_of_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_rect_pack.h:132](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L132) · [stb_rect_pack.h:152](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L152)


<a id="method-capi_00aefcbf38860088"></a>
## `stbrp_setup_heuristic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `context` | `stbrp_context *` | Parameter of the source C declaration. |
| `heuristic` | `int` | Parameter of the source C declaration. |

```c
STBRP_DEF void stbrp_setup_heuristic ( stbrp_context * context , int heuristic )
```

Optionally call this function after init but before doing any packing to change the handling of the out-of-temp-memory scenario, described above. If you call init again, this will be reset to the default (false).

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbrp_setup_heuristic(context := input_context; heuristic := input_heuristic)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_rect_pack.h:153](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L153) · [stb_rect_pack.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L158)


<a id="method-capi_c2548970fa8dcf88"></a>
## `stbsp_set_separators`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `comma` | `char` | Parameter of the source C declaration. |
| `period` | `char` | Parameter of the source C declaration. |

```c
extern void stbsp_set_separators ( char comma , char period )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\stb\stbsp_set_separators(comma := input_comma; period := input_period)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_sprintf.h:214](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L214)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_756a3c9aeecce38b"></a>
## `stbsp_snprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `char *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `fmt` | `char const *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern int stbsp_snprintf ( char * buf , int count , char const * fmt , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [stb_sprintf.h:211](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_92920780d2264111"></a>
## `stbsp_sprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `char *` | Parameter of the source C declaration. |
| `fmt` | `char const *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern int stbsp_sprintf ( char * buf , char const * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [stb_sprintf.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f546e3a07ae66df"></a>
## `stbsp_vsnprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `char *` | Parameter of the source C declaration. |
| `count` | `int` | Parameter of the source C declaration. |
| `fmt` | `char const *` | Parameter of the source C declaration. |
| `va` | `va_list` | Parameter of the source C declaration. |

```c
extern int stbsp_vsnprintf ( char * buf , int count , char const * fmt , va_list va )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\stb\stbsp_vsnprintf(buf := input_buf; count := input_count; fmt := input_fmt; va := input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_sprintf.h:209](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L209)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_559c22560b0d2966"></a>
## `stbsp_vsprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `char *` | Parameter of the source C declaration. |
| `fmt` | `char const *` | Parameter of the source C declaration. |
| `va` | `va_list` | Parameter of the source C declaration. |

```c
extern int stbsp_vsprintf ( char * buf , char const * fmt , va_list va )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\stb\stbsp_vsprintf(buf := input_buf; fmt := input_fmt; va := input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_sprintf.h:208](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L208)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c77a61bc6bff860e"></a>
## `stbsp_vsprintfcb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `callback` | `STBSP_SPRINTFCB *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |
| `buf` | `char *` | Parameter of the source C declaration. |
| `fmt` | `char const *` | Parameter of the source C declaration. |
| `va` | `va_list` | Parameter of the source C declaration. |

```c
extern int stbsp_vsprintfcb ( STBSP_SPRINTFCB * callback , void * user , char * buf , char const * fmt , va_list va )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\stb\stbsp_vsprintfcb(callback := input_callback; user := input_user; buf := input_buf; fmt := input_fmt; va := input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_sprintf.h:213](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L213)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_715d3351c35f2904"></a>
## `stbte_action`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `act` | `enum stbte_action` | Parameter of the source C declaration. |

```c
extern void stbte_action ( stbte_tilemap * tm , enum stbte_action act )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_action(tm := input_tm; act := input_act)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:438](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L438)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dabac9fe3dccbdce"></a>
## `stbte_clear_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |

```c
extern void stbte_clear_map ( stbte_tilemap * tm )
```

set the dimensions of the level, overrides previous stbte_create_map() values or anything the user has changed

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_clear_map(tm := input_tm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:467](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L467) · [stb_tilemap_editor.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L470)


<a id="method-capi_511292a4e83e5d18"></a>
## `stbte_create_map`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `map_x` | `int` | Parameter of the source C declaration. |
| `map_y` | `int` | Parameter of the source C declaration. |
| `map_layers` | `int` | Parameter of the source C declaration. |
| `spacing_x` | `int` | Parameter of the source C declaration. |
| `spacing_y` | `int` | Parameter of the source C declaration. |
| `max_tiles` | `int` | Parameter of the source C declaration. |

```c
extern stbte_tilemap * stbte_create_map ( int map_x , int map_y , int map_layers , int spacing_x , int spacing_y , int max_tiles )
```

/////

creation

**Native result:** `stbte_tilemap *`.

**Call shape:**

```lm2
image\stb\stbte_create_map(map_x := input_map_x; map_y := input_map_y; map_layers := input_map_layers; spacing_x := input_spacing_x; spacing_y := input_spacing_y; max_tiles := input_max_tiles)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:362](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L362) · [stb_tilemap_editor.h:367](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L367)


<a id="method-capi_4fb3a4259d2c5406"></a>
## `stbte_define_tile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `id` | `unsigned short` | Parameter of the source C declaration. |
| `layermask` | `unsigned int` | Parameter of the source C declaration. |
| `category` | `const char *` | Parameter of the source C declaration. |

```c
extern void stbte_define_tile ( stbte_tilemap * tm , unsigned short id , unsigned int layermask , const char * category )
```

create an editable tilemap map_x : dimensions of map horizontally (user can change this in editor), <= STBTE_MAX_TILEMAP_X map_y : dimensions of map vertically (user can change this in editor) <= STBTE_MAX_TILEMAP_Y map_layers : number of layers to use (fixed), <= STBTE_MAX_LAYERS spacing_x : initial horizontal distance between left edges of map tiles in stb_tilemap_editor pixels spacing_y : initial vertical distance between top edges of map tiles in stb_tilemap_editor pixels max_tiles : maximum number of tiles that can defined

If insufficient memory, returns NULL

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_define_tile(tm := input_tm; id := input_id; layermask := input_layermask; category := input_category)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:368](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L368) · [stb_tilemap_editor.h:378](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L378)


<a id="method-capi_806236b1268dae8d"></a>
## `stbte_draw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |

```c
extern void stbte_draw ( stbte_tilemap * tm )
```

call this once to set the size; if you resize, call it again

//////

every frame

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_draw(tm := input_tm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:388](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L388) · [stb_tilemap_editor.h:396](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L396)


<a id="method-capi_a7605ed409c7cf0d"></a>
## `stbte_get_dimensions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `max_x` | `int *` | Parameter of the source C declaration. |
| `max_y` | `int *` | Parameter of the source C declaration. |

```c
extern void stbte_get_dimensions ( stbte_tilemap * tm , int * max_x , int * max_y )
```

/////////////

save/load

There is no editor file format. You have to save and load the data yourself
through the following functions. You can also use these functions to get the
data to generate game-formatted levels directly. (But make sure you save
first! You may also want to autosave to a temp file periodically, etc etc.)

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_get_dimensions(tm := input_tm; max_x := input_max_x; max_y := input_max_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:440](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L440) · [stb_tilemap_editor.h:451](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L451)


<a id="method-capi_af3317934b98a7f6"></a>
## `stbte_get_link`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `destx` | `int *` | Parameter of the source C declaration. |
| `desty` | `int *` | Parameter of the source C declaration. |

```c
extern void stbte_get_link ( stbte_tilemap * tm , int x , int y , int * destx , int * desty )
```

get the property array associated with the tile at x,y. this is an array of floats that is STBTE_MAX_PROPERTIES in length; you have to interpret the slots according to the semantics you've chosen

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_get_link(tm := input_tm; x := input_x; y := input_y; destx := input_destx; desty := input_desty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:459](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L459) · [stb_tilemap_editor.h:463](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L463)


<a id="method-capi_4a0d48d8520c0ff9"></a>
## `stbte_get_properties`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
extern float * stbte_get_properties ( stbte_tilemap * tm , int x , int y )
```

returns an array of shorts that is 'map_layers' in length. each short is either one of the tile_id values from define_tile, or STBTE_EMPTY.

**Native result:** `float *`.

**Call shape:**

```lm2
image\stb\stbte_get_properties(tm := input_tm; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:455](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L455) · [stb_tilemap_editor.h:458](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L458)


<a id="method-capi_2c4cadb7c10b5f9c"></a>
## `stbte_get_tile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
extern short * stbte_get_tile ( stbte_tilemap * tm , int x , int y )
```

get the dimensions of the level, since the user can change them

**Native result:** `short *`.

**Call shape:**

```lm2
image\stb\stbte_get_tile(tm := input_tm; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:452](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L452) · [stb_tilemap_editor.h:454](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L454)


<a id="method-capi_5fc3b37f804d5b6f"></a>
## `stbte_mouse_button`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `right` | `int` | Parameter of the source C declaration. |
| `down` | `int` | Parameter of the source C declaration. |
| `shifted` | `int` | Parameter of the source C declaration. |
| `scrollkey` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_mouse_button ( stbte_tilemap * tm , int x , int y , int right , int down , int shifted , int scrollkey )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_mouse_button(tm := input_tm; x := input_x; y := input_y; right := input_right; down := input_down; shifted := input_shifted; scrollkey := input_scrollkey)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:411](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L411)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d8c6aeb7b46cccf"></a>
## `stbte_mouse_move`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `shifted` | `int` | Parameter of the source C declaration. |
| `scrollkey` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_mouse_move ( stbte_tilemap * tm , int x , int y , int shifted , int scrollkey )
```

otherwise, hook these up explicitly:

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_mouse_move(tm := input_tm; x := input_x; y := input_y; shifted := input_shifted; scrollkey := input_scrollkey)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:409](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L409) · [stb_tilemap_editor.h:410](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L410)


<a id="method-capi_f6f9ee0790aaa186"></a>
## `stbte_mouse_sdl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `sdl_event` | `const void *` | Parameter of the source C declaration. |
| `xscale` | `float` | Parameter of the source C declaration. |
| `yscale` | `float` | Parameter of the source C declaration. |
| `xoffset` | `int` | Parameter of the source C declaration. |
| `yoffset` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_mouse_sdl ( stbte_tilemap * tm , const void * sdl_event , float xscale , float yscale , int xoffset , int yoffset )
```

/////////

user input

if you're using SDL, call the next function for SDL_MOUSEMOTION, SDL_MOUSEBUTTONDOWN, SDL_MOUSEBUTTONUP, SDL_MOUSEWHEEL;
the transformation lets you scale from SDL mouse coords to stb_tilemap_editor coords

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_mouse_sdl(tm := input_tm; sdl_event := input_sdl_event; xscale := input_xscale; yscale := input_yscale; xoffset := input_xoffset; yoffset := input_yoffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:400](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L400) · [stb_tilemap_editor.h:407](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L407)


<a id="method-capi_6d06964fb6fff5d4"></a>
## `stbte_mouse_wheel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `vscroll` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_mouse_wheel ( stbte_tilemap * tm , int x , int y , int vscroll )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_mouse_wheel(tm := input_tm; x := input_x; y := input_y; vscroll := input_vscroll)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:412](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L412)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9588c99fd0c14ae8"></a>
## `stbte_set_background_tile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `id` | `short` | Parameter of the source C declaration. |

```c
extern void stbte_set_background_tile ( stbte_tilemap * tm , short id )
```

set a link going from x,y to destx,desty. to force no link, use destx=desty=-1

/////

optional

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_background_tile(tm := input_tm; id := input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L481) · [stb_tilemap_editor.h:489](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L489)


<a id="method-capi_ec07c5eec417aa7c"></a>
## `stbte_set_dimensions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `max_x` | `int` | Parameter of the source C declaration. |
| `max_y` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_set_dimensions ( stbte_tilemap * tm , int max_x , int max_y )
```

returns an array of map_layers shorts. each short is either one of the tile_id values from define_tile, or STBTE_EMPTY

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_dimensions(tm := input_tm; max_x := input_max_x; max_y := input_max_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:1200](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L1200) · [stb_tilemap_editor.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L466)


<a id="method-capi_4df59943f9f126f7"></a>
## `stbte_set_display`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x0` | `int` | Parameter of the source C declaration. |
| `y0` | `int` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_set_display ( int x0 , int y0 , int x1 , int y1 )
```

call this repeatedly for each tile to install the tile definitions into the editable tilemap tm : tilemap created by stbte_create_map id : unique identifier for each tile, 0 <= id < 32768 layermask : bitmask of which layers tile is allowed on: 1 = layer 0, 255 = layers 0..7 (note that onscreen, the editor numbers the layers from 1 not 0) layer 0 is the furthest back, layer 1 is just in front of layer 0, etc category : which category this tile is grouped in

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_display(x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:379](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L379) · [stb_tilemap_editor.h:387](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L387)


<a id="method-capi_d7c89bc5cab91b33"></a>
## `stbte_set_layername`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `layer` | `int` | Parameter of the source C declaration. |
| `layername` | `const char *` | Parameter of the source C declaration. |

```c
extern void stbte_set_layername ( stbte_tilemap * tm , int layer , const char * layername )
```

call this to set the spacing of map tiles and the spacing of palette tiles. if you rescale your display, call it again (e.g. you can implement map zooming yourself)

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_layername(tm := input_tm; layer := input_layer; layername := input_layername)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:498](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L498) · [stb_tilemap_editor.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L501)


<a id="method-capi_1191b307ec9adde5"></a>
## `stbte_set_link`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `destx` | `int` | Parameter of the source C declaration. |
| `desty` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_set_link ( stbte_tilemap * tm , int x , int y , int destx , int desty )
```

set the value of the n'th slot of the tile at x,y

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_link(tm := input_tm; x := input_x; y := input_y; destx := input_destx; desty := input_desty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:478](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L478) · [stb_tilemap_editor.h:480](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L480)


<a id="method-capi_e09398c2769cea36"></a>
## `stbte_set_property`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `n` | `int` | Parameter of the source C declaration. |
| `val` | `float` | Parameter of the source C declaration. |

```c
extern void stbte_set_property ( stbte_tilemap * tm , int x , int y , int n , float val )
```

tile is your tile_id from define_tile, or STBTE_EMPTY

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_property(tm := input_tm; x := input_x; y := input_y; n := input_n; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L475) · [stb_tilemap_editor.h:477](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L477)


<a id="method-capi_eeac7db476c9d225"></a>
## `stbte_set_sidewidths`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `left` | `int` | Parameter of the source C declaration. |
| `right` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_set_sidewidths ( int left , int right )
```

selects the tile to fill the bottom layer with and used to clear bottom tiles to; should be same ID as

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_sidewidths(left := input_left; right := input_right)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:490](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L490) · [stb_tilemap_editor.h:493](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L493)


<a id="method-capi_05f69fb1070ac321"></a>
## `stbte_set_spacing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `spacing_x` | `int` | Parameter of the source C declaration. |
| `spacing_y` | `int` | Parameter of the source C declaration. |
| `palette_spacing_x` | `int` | Parameter of the source C declaration. |
| `palette_spacing_y` | `int` | Parameter of the source C declaration. |

```c
extern void stbte_set_spacing ( stbte_tilemap * tm , int spacing_x , int spacing_y , int palette_spacing_x , int palette_spacing_y )
```

call this once to set the left & right side widths. don't call it again since the user can change it

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_spacing(tm := input_tm; spacing_x := input_spacing_x; spacing_y := input_spacing_y; palette_spacing_x := input_palette_spacing_x; palette_spacing_y := input_palette_spacing_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:494](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L494) · [stb_tilemap_editor.h:497](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L497)


<a id="method-capi_8b7857ec52df51c1"></a>
## `stbte_set_tile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `layer` | `int` | Parameter of the source C declaration. |
| `tile` | `signed short` | Parameter of the source C declaration. |

```c
extern void stbte_set_tile ( stbte_tilemap * tm , int x , int y , int layer , signed short tile )
```

clears the map, including the region outside the defined region, so if the user expands the map, they won't see garbage there

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_set_tile(tm := input_tm; x := input_x; y := input_y; layer := input_layer; tile := input_tile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L471) · [stb_tilemap_editor.h:474](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L474)


<a id="method-capi_a6f92922be9c6daf"></a>
## `stbte_tick`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `stbte_tilemap *` | Parameter of the source C declaration. |
| `time_in_seconds_since_last_frame` | `float` | Parameter of the source C declaration. |

```c
extern void stbte_tick ( stbte_tilemap * tm , float time_in_seconds_since_last_frame )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\stb\stbte_tick(tm := input_tm; time_in_seconds_since_last_frame := input_time_in_seconds_since_last_frame)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_tilemap_editor.h:398](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_tilemap_editor.h#L398)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31c1b15144c8f4fd"></a>
## `stbtt_BakeFontBitmap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const unsigned char *` | Parameter of the source C declaration. |
| `offset` | `int` | Parameter of the source C declaration. |
| `pixel_height` | `float` | Parameter of the source C declaration. |
| `pixels` | `unsigned char *` | Parameter of the source C declaration. |
| `pw` | `int` | Parameter of the source C declaration. |
| `ph` | `int` | Parameter of the source C declaration. |
| `first_char` | `int` | Parameter of the source C declaration. |
| `num_chars` | `int` | Parameter of the source C declaration. |
| `chardata` | `stbtt_bakedchar *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_BakeFontBitmap ( const unsigned char * data , int offset , float pixel_height , unsigned char * pixels , int pw , int ph , int first_char , int num_chars , stbtt_bakedchar * chardata )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_BakeFontBitmap(data := input_data; offset := input_offset; pixel_height := input_pixel_height; pixels := input_pixels; pw := input_pw; ph := input_ph; first_char := input_first_char; num_chars := input_num_chars; chardata := input_chardata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L537)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba1ec8be22fdecc7"></a>
## `stbtt_CompareUTF8toUTF16_bigendian`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s1` | `const char *` | Parameter of the source C declaration. |
| `len1` | `int` | Parameter of the source C declaration. |
| `s2` | `const char *` | Parameter of the source C declaration. |
| `len2` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_CompareUTF8toUTF16_bigendian ( const char * s1 , int len1 , const char * s2 , int len2 )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_CompareUTF8toUTF16_bigendian(s1 := input_s1; len1 := input_len1; s2 := input_s2; len2 := input_len2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:1049](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1049)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ce163514c6fa80a"></a>
## `stbtt_FindGlyphIndex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `unicode_codepoint` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_FindGlyphIndex ( const stbtt_fontinfo * info , int unicode_codepoint )
```

Given an offset into the file that defines a font, this function builds the necessary cached info for the rest of the system. You must allocate the stbtt_fontinfo yourself, and stbtt_InitFont will fill it out. You don't need to do anything special to free it, because the contents are pure value data with no additional data structures. Returns 0 on failure.

///////////////////////////////////////////////////////////////////////////

CHARACTER TO GLYPH-INDEX CONVERSION

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_FindGlyphIndex(info := input_info; unicode_codepoint := input_unicode_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L738) · [stb_truetype.h:749](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L749)


<a id="method-capi_1d388d4ec20cd9ff"></a>
## `stbtt_FindMatchingFont`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fontdata` | `const unsigned char *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_FindMatchingFont ( const unsigned char * fontdata , const char * name , int flags )
```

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
pixels, you would compare against (180-36.0*3)/255 = 72/255. The above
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

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_FindMatchingFont(fontdata := input_fontdata; name := input_name; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:967](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L967) · [stb_truetype.h:1038](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1038)


<a id="method-capi_34837e5b78113425"></a>
## `stbtt_FindSVGDoc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `gl` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF unsigned char * stbtt_FindSVGDoc ( const stbtt_fontinfo * info , int gl )
```

frees the data allocated above

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
text\font\stb\stbtt_FindSVGDoc(info := input_info; gl := input_gl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L875) · [stb_truetype.h:877](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L877)


<a id="method-capi_54f6f7d976b3da29"></a>
## `stbtt_FreeBitmap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bitmap` | `unsigned char *` | Parameter of the source C declaration. |
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_FreeBitmap ( unsigned char * bitmap , void * userdata )
```

fills svg with the character's SVG data. returns data size or 0 if SVG not found.

///////////////////////////////////////////////////////////////////////////

BITMAP RENDERING

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_FreeBitmap(bitmap := input_bitmap; userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:880](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L880) · [stb_truetype.h:888](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L888)


<a id="method-capi_b83cb527a23b4f75"></a>
## `stbtt_FreeSDF`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bitmap` | `unsigned char *` | Parameter of the source C declaration. |
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_FreeSDF ( unsigned char * bitmap , void * userdata )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_FreeSDF(bitmap := input_bitmap; userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:962](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L962)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1664a7c19edeba7"></a>
## `stbtt_FreeShape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `vertices` | `stbtt_vertex *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_FreeShape ( const stbtt_fontinfo * info , stbtt_vertex * vertices )
```

returns # of vertices and fills *vertices with the pointer to them these are expressed in "unscaled" coordinates

The shape is a series of contours. Each one starts with
a STBTT_moveto, then consists of a series of mixed
STBTT_lineto and STBTT_curveto segments. A lineto
draws a line from previous endpoint to its x,y; a curveto
draws a quadratic bezier from previous endpoint to
its x,y, using cx,cy as the bezier control point.

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_FreeShape(info := input_info; vertices := input_vertices)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:864](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L864) · [stb_truetype.h:874](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L874)


<a id="method-capi_76c8c0417902bfe2"></a>
## `stbtt_GetBakedQuad`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `chardata` | `const stbtt_bakedchar *` | Parameter of the source C declaration. |
| `pw` | `int` | Parameter of the source C declaration. |
| `ph` | `int` | Parameter of the source C declaration. |
| `char_index` | `int` | Parameter of the source C declaration. |
| `xpos` | `float *` | Parameter of the source C declaration. |
| `ypos` | `float *` | Parameter of the source C declaration. |
| `q` | `stbtt_aligned_quad *` | Parameter of the source C declaration. |
| `opengl_fillrule` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetBakedQuad ( const stbtt_bakedchar * chardata , int pw , int ph , int char_index , float * xpos , float * ypos , stbtt_aligned_quad * q , int opengl_fillrule )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetBakedQuad(chardata := input_chardata; pw := input_pw; ph := input_ph; char_index := input_char_index; xpos := input_xpos; ypos := input_ypos; q := input_q; opengl_fillrule := input_opengl_fillrule)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L553)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2fcb8f5df8f3f61"></a>
## `stbtt_GetCodepointBitmap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |
| `width` | `int *` | Parameter of the source C declaration. |
| `height` | `int *` | Parameter of the source C declaration. |
| `xoff` | `int *` | Parameter of the source C declaration. |
| `yoff` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF unsigned char * stbtt_GetCodepointBitmap ( const stbtt_fontinfo * info , float scale_x , float scale_y , int codepoint , int * width , int * height , int * xoff , int * yoff )
```

frees the bitmap allocated below

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointBitmap(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; codepoint := input_codepoint; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:889](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L889) · [stb_truetype.h:891](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L891)


<a id="method-capi_0fa04ae3cf9e49ac"></a>
## `stbtt_GetCodepointBitmapBox`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `ix0` | `int *` | Parameter of the source C declaration. |
| `iy0` | `int *` | Parameter of the source C declaration. |
| `ix1` | `int *` | Parameter of the source C declaration. |
| `iy1` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetCodepointBitmapBox ( const stbtt_fontinfo * font , int codepoint , float scale_x , float scale_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

same as stbtt_MakeCodepointBitmapSubpixel, but prefiltering is performed (see stbtt_PackSetOversampling)

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBox(font := input_font; codepoint := input_codepoint; scale_x := input_scale_x; scale_y := input_scale_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:915](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L915) · [stb_truetype.h:918](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L918)


<a id="method-capi_abc6931c06e702cc"></a>
## `stbtt_GetCodepointBitmapBoxSubpixel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `ix0` | `int *` | Parameter of the source C declaration. |
| `iy0` | `int *` | Parameter of the source C declaration. |
| `ix1` | `int *` | Parameter of the source C declaration. |
| `iy1` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetCodepointBitmapBoxSubpixel ( const stbtt_fontinfo * font , int codepoint , float scale_x , float scale_y , float shift_x , float shift_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

get the bbox of the bitmap centered around the glyph origin; so the bitmap width is ix1-ix0, height is iy1-iy0, and location to place the bitmap top left is (leftSideBearing*scale,iy0). (Note that the bitmap uses y-increases-down, but the shape uses y-increases-up, so CodepointBitmapBox and CodepointBox are inverted.)

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointBitmapBoxSubpixel(font := input_font; codepoint := input_codepoint; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:919](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L919) · [stb_truetype.h:925](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L925)


<a id="method-capi_45c81b55e7b4835b"></a>
## `stbtt_GetCodepointBitmapSubpixel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |
| `width` | `int *` | Parameter of the source C declaration. |
| `height` | `int *` | Parameter of the source C declaration. |
| `xoff` | `int *` | Parameter of the source C declaration. |
| `yoff` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF unsigned char * stbtt_GetCodepointBitmapSubpixel ( const stbtt_fontinfo * info , float scale_x , float scale_y , float shift_x , float shift_y , int codepoint , int * width , int * height , int * xoff , int * yoff )
```

allocates a large-enough single-channel 8bpp bitmap and renders the specified character/glyph at the specified scale into it, with antialiasing. 0 is no coverage (transparent), 255 is fully covered (opaque). *width & *height are filled out with the width & height of the bitmap, which is stored left-to-right, top-to-bottom.

xoff/yoff are the offset it pixel space from the glyph origin to the top-left of the bitmap

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointBitmapSubpixel(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; codepoint := input_codepoint; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:892](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L892) · [stb_truetype.h:900](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L900)


<a id="method-capi_9aac3fcb8f60a71b"></a>
## `stbtt_GetCodepointBox`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |
| `x0` | `int *` | Parameter of the source C declaration. |
| `y0` | `int *` | Parameter of the source C declaration. |
| `x1` | `int *` | Parameter of the source C declaration. |
| `y1` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetCodepointBox ( const stbtt_fontinfo * info , int codepoint , int * x0 , int * y0 , int * x1 , int * y1 )
```

an additional amount to add to the 'advance' value between ch1 and ch2

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointBox(info := input_info; codepoint := input_codepoint; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:810](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L810) · [stb_truetype.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L812)


<a id="method-capi_a9204f079e2ed5f9"></a>
## `stbtt_GetCodepointHMetrics`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |
| `advanceWidth` | `int *` | Parameter of the source C declaration. |
| `leftSideBearing` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetCodepointHMetrics ( const stbtt_fontinfo * info , int codepoint , int * advanceWidth , int * leftSideBearing )
```

the underline position and thickness as defined in the "post" table

Returns 1 on success (table present), 0 on failure.

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointHMetrics(info := input_info; codepoint := input_codepoint; advanceWidth := input_advanceWidth; leftSideBearing := input_leftSideBearing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:800](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L800) · [stb_truetype.h:804](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L804)


<a id="method-capi_113d407437c1314f"></a>
## `stbtt_GetCodepointKernAdvance`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `ch1` | `int` | Parameter of the source C declaration. |
| `ch2` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetCodepointKernAdvance ( const stbtt_fontinfo * info , int ch1 , int ch2 )
```

leftSideBearing is the offset from the current horizontal position to the left edge of the character advanceWidth is the offset from the current horizontal position to the next horizontal position these are expressed in unscaled coordinates

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointKernAdvance(info := input_info; ch1 := input_ch1; ch2 := input_ch2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:805](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L805) · [stb_truetype.h:809](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L809)


<a id="method-capi_c81c40eb31d4d962"></a>
## `stbtt_GetCodepointSDF`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `scale` | `float` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |
| `padding` | `int` | Parameter of the source C declaration. |
| `onedge_value` | `unsigned char` | Parameter of the source C declaration. |
| `pixel_dist_scale` | `float` | Parameter of the source C declaration. |
| `width` | `int *` | Parameter of the source C declaration. |
| `height` | `int *` | Parameter of the source C declaration. |
| `xoff` | `int *` | Parameter of the source C declaration. |
| `yoff` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF unsigned char * stbtt_GetCodepointSDF ( const stbtt_fontinfo * info , float scale , int codepoint , int padding , unsigned char onedge_value , float pixel_dist_scale , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointSDF(info := input_info; scale := input_scale; codepoint := input_codepoint; padding := input_padding; onedge_value := input_onedge_value; pixel_dist_scale := input_pixel_dist_scale; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:966](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L966)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3307e57ef7bbf927"></a>
## `stbtt_GetCodepointSVG`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `unicode_codepoint` | `int` | Parameter of the source C declaration. |
| `svg` | `const char * *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetCodepointSVG ( const stbtt_fontinfo * info , int unicode_codepoint , const char * * svg )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointSVG(info := input_info; unicode_codepoint := input_unicode_codepoint; svg := input_svg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L878)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a6724ce88b93923"></a>
## `stbtt_GetCodepointShape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `unicode_codepoint` | `int` | Parameter of the source C declaration. |
| `vertices` | `stbtt_vertex * *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetCodepointShape ( const stbtt_fontinfo * info , int unicode_codepoint , stbtt_vertex * * vertices )
```

returns non-zero if nothing is drawn for this glyph

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetCodepointShape(info := input_info; unicode_codepoint := input_unicode_codepoint; vertices := input_vertices)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:860](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L860) · [stb_truetype.h:862](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L862)


<a id="method-capi_0f3421ec8b0096aa"></a>
## `stbtt_GetFontBoundingBox`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `x0` | `int *` | Parameter of the source C declaration. |
| `y0` | `int *` | Parameter of the source C declaration. |
| `x1` | `int *` | Parameter of the source C declaration. |
| `y1` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetFontBoundingBox ( const stbtt_fontinfo * info , int * x0 , int * y0 , int * x1 , int * y1 )
```

analogous to GetFontVMetrics, but returns the "typographic" values from the OS/2 table (specific to MS/Windows TTF files).

Returns 1 on success (table present), 0 on failure.

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetFontBoundingBox(info := input_info; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:791](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L791) · [stb_truetype.h:796](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L796)


<a id="method-capi_3e5fd449fa1ed91d"></a>
## `stbtt_GetFontHMetrics`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `vertTypoAscender` | `int *` | Parameter of the source C declaration. |
| `vertTypoDescender` | `int *` | Parameter of the source C declaration. |
| `vertTypoLineGap` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetFontHMetrics ( const stbtt_fontinfo * info , int * vertTypoAscender , int * vertTypoDescender , int * vertTypoLineGap )
```

ascent is the coordinate above the baseline the font extends; descent is the coordinate below the baseline the font extends (i.e. it is typically negative) lineGap is the spacing between one row's descent and the next row's ascent... so you should advance the vertical position by "*ascent - *descent + *lineGap" these are expressed in unscaled coordinates, so you must multiply by the scale factor for a given size

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetFontHMetrics(info := input_info; vertTypoAscender := input_vertTypoAscender; vertTypoDescender := input_vertTypoDescender; vertTypoLineGap := input_vertTypoLineGap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:780](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L780) · [stb_truetype.h:787](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L787)


<a id="method-capi_b7d3d3b0e0ccc2fa"></a>
## `stbtt_GetFontNameDefault`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `output_buffer` | `char *` | Parameter of the source C declaration. |
| `output_buffer_len` | `size_t` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetFontNameDefault ( const stbtt_fontinfo * font , char * output_buffer , size_t output_buffer_len )
```

returns the string (which may be big-endian double byte, e.g. for unicode) and puts the length in bytes in *length.

some of the values for the IDs are below; for more see the truetype spec:
https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6name.html
http://www.microsoft.com/typography/otspec/name.htm

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetFontNameDefault(font := input_font; output_buffer := input_output_buffer; output_buffer_len := input_output_buffer_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:1054](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1054) · [stb_truetype.h:1061](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1061)


<a id="method-capi_a7978dd191a94fd7"></a>
## `stbtt_GetFontNameString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `length` | `int *` | Parameter of the source C declaration. |
| `platformID` | `int` | Parameter of the source C declaration. |
| `encodingID` | `int` | Parameter of the source C declaration. |
| `languageID` | `int` | Parameter of the source C declaration. |
| `nameID` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF const char * stbtt_GetFontNameString ( const stbtt_fontinfo * font , int * length , int platformID , int encodingID , int languageID , int nameID )
```

returns 1/0 whether the first string interpreted as utf8 is identical to the second string interpreted as big-endian utf16... useful for strings from next func

**Native result:** `const char *`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetFontNameString(font := input_font; length := input_length; platformID := input_platformID; encodingID := input_encodingID; languageID := input_languageID; nameID := input_nameID)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:1050](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1050) · [stb_truetype.h:1053](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L1053)


<a id="method-capi_a63cb12e8e481b00"></a>
## `stbtt_GetFontOffsetForIndex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const unsigned char *` | Parameter of the source C declaration. |
| `index` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetFontOffsetForIndex ( const unsigned char * data , int index )
```

This function will determine the number of fonts in a font file. TrueType collection (.ttc) files may contain multiple fonts, while TrueType font (.ttf) files only contain one font. The number of fonts can be used for indexing with the previous function where the index is between zero and one less than the total fonts. If an error occurs, -1 is returned.

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetFontOffsetForIndex(data := input_data; index := input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:702](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L702) · [stb_truetype.h:708](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L708)


<a id="method-capi_a8c582c985c251ae"></a>
## `stbtt_GetFontUnderlineMetrics`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `position` | `int *` | Parameter of the source C declaration. |
| `thickness` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetFontUnderlineMetrics ( const stbtt_fontinfo * info , int * position , int * thickness )
```

the bounding box around all possible characters

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetFontUnderlineMetrics(info := input_info; position := input_position; thickness := input_thickness)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:797](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L797) · [stb_truetype.h:799](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L799)


<a id="method-capi_b0a4056c7052fe65"></a>
## `stbtt_GetFontVMetrics`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `ascent` | `int *` | Parameter of the source C declaration. |
| `descent` | `int *` | Parameter of the source C declaration. |
| `lineGap` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetFontVMetrics ( const stbtt_fontinfo * info , int * ascent , int * descent , int * lineGap )
```

computes a scale factor to produce a font whose EM size is mapped to 'pixels' tall. This is probably what traditional APIs compute, but I'm not positive.

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetFontVMetrics(info := input_info; ascent := input_ascent; descent := input_descent; lineGap := input_lineGap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:775](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L775) · [stb_truetype.h:779](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L779)


<a id="method-capi_013af1b2b2453109"></a>
## `stbtt_GetFontVMetricsOS2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `typoAscent` | `int *` | Parameter of the source C declaration. |
| `typoDescent` | `int *` | Parameter of the source C declaration. |
| `typoLineGap` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetFontVMetricsOS2 ( const stbtt_fontinfo * info , int * typoAscent , int * typoDescent , int * typoLineGap )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetFontVMetricsOS2(info := input_info; typoAscent := input_typoAscent; typoDescent := input_typoDescent; typoLineGap := input_typoLineGap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:790](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L790)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa89d79d6f8641eb"></a>
## `stbtt_GetGlyphBitmap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `glyph` | `int` | Parameter of the source C declaration. |
| `width` | `int *` | Parameter of the source C declaration. |
| `height` | `int *` | Parameter of the source C declaration. |
| `xoff` | `int *` | Parameter of the source C declaration. |
| `yoff` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF unsigned char * stbtt_GetGlyphBitmap ( const stbtt_fontinfo * info , float scale_x , float scale_y , int glyph , int * width , int * height , int * xoff , int * yoff )
```

same as stbtt_GetCodepointBitmapBox, but you can specify a subpixel shift for the character

the following functions are equivalent to the above functions, but operate
on glyph indices instead of Unicode codepoints (for efficiency)

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphBitmap(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; glyph := input_glyph; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:926](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L926) · [stb_truetype.h:931](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L931)


<a id="method-capi_83c3387019b897ff"></a>
## `stbtt_GetGlyphBitmapBox`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `glyph` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `ix0` | `int *` | Parameter of the source C declaration. |
| `iy0` | `int *` | Parameter of the source C declaration. |
| `ix1` | `int *` | Parameter of the source C declaration. |
| `iy1` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetGlyphBitmapBox ( const stbtt_fontinfo * font , int glyph , float scale_x , float scale_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBox(font := input_font; glyph := input_glyph; scale_x := input_scale_x; scale_y := input_scale_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:936](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L936)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0b33d68b6dea4f41"></a>
## `stbtt_GetGlyphBitmapBoxSubpixel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `glyph` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `ix0` | `int *` | Parameter of the source C declaration. |
| `iy0` | `int *` | Parameter of the source C declaration. |
| `ix1` | `int *` | Parameter of the source C declaration. |
| `iy1` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetGlyphBitmapBoxSubpixel ( const stbtt_fontinfo * font , int glyph , float scale_x , float scale_y , float shift_x , float shift_y , int * ix0 , int * iy0 , int * ix1 , int * iy1 )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphBitmapBoxSubpixel(font := input_font; glyph := input_glyph; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; ix0 := input_ix0; iy0 := input_iy0; ix1 := input_ix1; iy1 := input_iy1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:937](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L937)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e477a172496d271"></a>
## `stbtt_GetGlyphBitmapSubpixel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `glyph` | `int` | Parameter of the source C declaration. |
| `width` | `int *` | Parameter of the source C declaration. |
| `height` | `int *` | Parameter of the source C declaration. |
| `xoff` | `int *` | Parameter of the source C declaration. |
| `yoff` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF unsigned char * stbtt_GetGlyphBitmapSubpixel ( const stbtt_fontinfo * info , float scale_x , float scale_y , float shift_x , float shift_y , int glyph , int * width , int * height , int * xoff , int * yoff )
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphBitmapSubpixel(info := input_info; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; glyph := input_glyph; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:932](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L932)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_92af9fea25f18ebb"></a>
## `stbtt_GetGlyphBox`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `glyph_index` | `int` | Parameter of the source C declaration. |
| `x0` | `int *` | Parameter of the source C declaration. |
| `y0` | `int *` | Parameter of the source C declaration. |
| `x1` | `int *` | Parameter of the source C declaration. |
| `y1` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetGlyphBox ( const stbtt_fontinfo * info , int glyph_index , int * x0 , int * y0 , int * x1 , int * y1 )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphBox(info := input_info; glyph_index := input_glyph_index; x0 := input_x0; y0 := input_y0; x1 := input_x1; y1 := input_y1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:818](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L818)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_489d9036355a66ef"></a>
## `stbtt_GetGlyphHMetrics`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `glyph_index` | `int` | Parameter of the source C declaration. |
| `advanceWidth` | `int *` | Parameter of the source C declaration. |
| `leftSideBearing` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetGlyphHMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceWidth , int * leftSideBearing )
```

Gets the bounding box of the visible part of the glyph, in unscaled coordinates

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphHMetrics(info := input_info; glyph_index := input_glyph_index; advanceWidth := input_advanceWidth; leftSideBearing := input_leftSideBearing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:813](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L813) · [stb_truetype.h:815](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L815)


<a id="method-capi_c72f68e197285ca7"></a>
## `stbtt_GetGlyphKernAdvance`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `glyph1` | `int` | Parameter of the source C declaration. |
| `glyph2` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetGlyphKernAdvance ( const stbtt_fontinfo * info , int glyph1 , int glyph2 )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphKernAdvance(info := input_info; glyph1 := input_glyph1; glyph2 := input_glyph2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:817](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L817)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46c1e3194b691975"></a>
## `stbtt_GetGlyphSDF`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `scale` | `float` | Parameter of the source C declaration. |
| `glyph` | `int` | Parameter of the source C declaration. |
| `padding` | `int` | Parameter of the source C declaration. |
| `onedge_value` | `unsigned char` | Parameter of the source C declaration. |
| `pixel_dist_scale` | `float` | Parameter of the source C declaration. |
| `width` | `int *` | Parameter of the source C declaration. |
| `height` | `int *` | Parameter of the source C declaration. |
| `xoff` | `int *` | Parameter of the source C declaration. |
| `yoff` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF unsigned char * stbtt_GetGlyphSDF ( const stbtt_fontinfo * info , float scale , int glyph , int padding , unsigned char onedge_value , float pixel_dist_scale , int * width , int * height , int * xoff , int * yoff )
```

frees the SDF bitmap allocated below

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphSDF(info := input_info; scale := input_scale; glyph := input_glyph; padding := input_padding; onedge_value := input_onedge_value; pixel_dist_scale := input_pixel_dist_scale; width := input_width; height := input_height; xoff := input_xoff; yoff := input_yoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:963](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L963) · [stb_truetype.h:965](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L965)


<a id="method-capi_796693376c813002"></a>
## `stbtt_GetGlyphSVG`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `gl` | `int` | Parameter of the source C declaration. |
| `svg` | `const char * *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetGlyphSVG ( const stbtt_fontinfo * info , int gl , const char * * svg )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphSVG(info := input_info; gl := input_gl; svg := input_svg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L879)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a81821d53cfb931"></a>
## `stbtt_GetGlyphShape`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `glyph_index` | `int` | Parameter of the source C declaration. |
| `vertices` | `stbtt_vertex * *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetGlyphShape ( const stbtt_fontinfo * info , int glyph_index , stbtt_vertex * * vertices )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphShape(info := input_info; glyph_index := input_glyph_index; vertices := input_vertices)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:863](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L863)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_461d6ab56b748f98"></a>
## `stbtt_GetGlyphVMetrics`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `glyph_index` | `int` | Parameter of the source C declaration. |
| `advanceHeight` | `int *` | Parameter of the source C declaration. |
| `topSideBearing` | `int *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetGlyphVMetrics ( const stbtt_fontinfo * info , int glyph_index , int * advanceHeight , int * topSideBearing )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetGlyphVMetrics(info := input_info; glyph_index := input_glyph_index; advanceHeight := input_advanceHeight; topSideBearing := input_topSideBearing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:816](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L816)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_005b33f77b8b2ad4"></a>
## `stbtt_GetKerningTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `table` | `stbtt_kerningentry *` | Parameter of the source C declaration. |
| `table_length` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetKerningTable ( const stbtt_fontinfo * info , stbtt_kerningentry * table , int table_length )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetKerningTable(info := input_info; table := input_table; table_length := input_table_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:829](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L829)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_188da48024c3241a"></a>
## `stbtt_GetKerningTableLength`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetKerningTableLength ( const stbtt_fontinfo * info )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetKerningTableLength(info := input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:828](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L828)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b0769f198608214"></a>
## `stbtt_GetNumberOfFonts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const unsigned char *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_GetNumberOfFonts ( const unsigned char * data )
```

///////////////////////////////////////////////////////////////////////////

FONT LOADING

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetNumberOfFonts(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:695](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L695) · [stb_truetype.h:701](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L701)


<a id="method-capi_08a4515e10f25499"></a>
## `stbtt_GetPackedQuad`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `chardata` | `const stbtt_packedchar *` | Parameter of the source C declaration. |
| `pw` | `int` | Parameter of the source C declaration. |
| `ph` | `int` | Parameter of the source C declaration. |
| `char_index` | `int` | Parameter of the source C declaration. |
| `xpos` | `float *` | Parameter of the source C declaration. |
| `ypos` | `float *` | Parameter of the source C declaration. |
| `q` | `stbtt_aligned_quad *` | Parameter of the source C declaration. |
| `align_to_integer` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetPackedQuad ( const stbtt_packedchar * chardata , int pw , int ph , int char_index , float * xpos , float * ypos , stbtt_aligned_quad * q , int align_to_integer )
```

If skip != 0, this tells stb_truetype to skip any codepoints for which there is no corresponding glyph. If skip=0, which is the default, then codepoints without a glyph received the font's "missing character" glyph, typically an empty box by convention.

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetPackedQuad(chardata := input_chardata; pw := input_pw; ph := input_ph; char_index := input_char_index; xpos := input_xpos; ypos := input_ypos; q := input_q; align_to_integer := input_align_to_integer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:656](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L656) · [stb_truetype.h:661](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L661)


<a id="method-capi_e8233bff2977512d"></a>
## `stbtt_GetScaledFontVMetrics`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fontdata` | `const unsigned char *` | Parameter of the source C declaration. |
| `index` | `int` | Parameter of the source C declaration. |
| `size` | `float` | Parameter of the source C declaration. |
| `ascent` | `float *` | Parameter of the source C declaration. |
| `descent` | `float *` | Parameter of the source C declaration. |
| `lineGap` | `float *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_GetScaledFontVMetrics ( const unsigned char * fontdata , int index , float size , float * ascent , float * descent , float * lineGap )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_GetScaledFontVMetrics(fontdata := input_fontdata; index := input_index; size := input_size; ascent := input_ascent; descent := input_descent; lineGap := input_lineGap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:568](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L568)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_064eb1312e950004"></a>
## `stbtt_InitFont`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `stbtt_fontinfo *` | Parameter of the source C declaration. |
| `data` | `const unsigned char *` | Parameter of the source C declaration. |
| `offset` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_InitFont ( stbtt_fontinfo * info , const unsigned char * data , int offset )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_InitFont(info := input_info; data := input_data; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L737)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_734526c0ee35157a"></a>
## `stbtt_IsGlyphEmpty`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `glyph_index` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_IsGlyphEmpty ( const stbtt_fontinfo * info , int glyph_index )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_IsGlyphEmpty(info := input_info; glyph_index := input_glyph_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:859](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L859)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63faa20bd83e533c"></a>
## `stbtt_MakeCodepointBitmap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `output` | `unsigned char *` | Parameter of the source C declaration. |
| `out_w` | `int` | Parameter of the source C declaration. |
| `out_h` | `int` | Parameter of the source C declaration. |
| `out_stride` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_MakeCodepointBitmap ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , int codepoint )
```

the same as stbtt_GetCodepointBitmap, but you can specify a subpixel shift for the character

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_MakeCodepointBitmap(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:901](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L901) · [stb_truetype.h:904](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L904)


<a id="method-capi_680ed38b98edbeed"></a>
## `stbtt_MakeCodepointBitmapSubpixel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `output` | `unsigned char *` | Parameter of the source C declaration. |
| `out_w` | `int` | Parameter of the source C declaration. |
| `out_h` | `int` | Parameter of the source C declaration. |
| `out_stride` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_MakeCodepointBitmapSubpixel ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int codepoint )
```

the same as stbtt_GetCodepointBitmap, but you pass in storage for the bitmap in the form of 'output', with row spacing of 'out_stride' bytes. the bitmap is clipped to out_w/out_h bytes. Call stbtt_GetCodepointBitmapBox to get the width and height and positioning info for it first.

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixel(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:905](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L905) · [stb_truetype.h:910](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L910)


<a id="method-capi_a0a81f19afa31936"></a>
## `stbtt_MakeCodepointBitmapSubpixelPrefilter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `output` | `unsigned char *` | Parameter of the source C declaration. |
| `out_w` | `int` | Parameter of the source C declaration. |
| `out_h` | `int` | Parameter of the source C declaration. |
| `out_stride` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `oversample_x` | `int` | Parameter of the source C declaration. |
| `oversample_y` | `int` | Parameter of the source C declaration. |
| `sub_x` | `float *` | Parameter of the source C declaration. |
| `sub_y` | `float *` | Parameter of the source C declaration. |
| `codepoint` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_MakeCodepointBitmapSubpixelPrefilter ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int oversample_x , int oversample_y , float * sub_x , float * sub_y , int codepoint )
```

same as stbtt_MakeCodepointBitmap, but you can specify a subpixel shift for the character

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_MakeCodepointBitmapSubpixelPrefilter(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; oversample_x := input_oversample_x; oversample_y := input_oversample_y; sub_x := input_sub_x; sub_y := input_sub_y; codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:911](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L911) · [stb_truetype.h:914](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L914)


<a id="method-capi_031a6f26cb84b557"></a>
## `stbtt_MakeGlyphBitmap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `output` | `unsigned char *` | Parameter of the source C declaration. |
| `out_w` | `int` | Parameter of the source C declaration. |
| `out_h` | `int` | Parameter of the source C declaration. |
| `out_stride` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `glyph` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_MakeGlyphBitmap ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , int glyph )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_MakeGlyphBitmap(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; glyph := input_glyph)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:933](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L933)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a52be9f9ed95f5f4"></a>
## `stbtt_MakeGlyphBitmapSubpixel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `output` | `unsigned char *` | Parameter of the source C declaration. |
| `out_w` | `int` | Parameter of the source C declaration. |
| `out_h` | `int` | Parameter of the source C declaration. |
| `out_stride` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `glyph` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_MakeGlyphBitmapSubpixel ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int glyph )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixel(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; glyph := input_glyph)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:934](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L934)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c082555542385f1f"></a>
## `stbtt_MakeGlyphBitmapSubpixelPrefilter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `output` | `unsigned char *` | Parameter of the source C declaration. |
| `out_w` | `int` | Parameter of the source C declaration. |
| `out_h` | `int` | Parameter of the source C declaration. |
| `out_stride` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `oversample_x` | `int` | Parameter of the source C declaration. |
| `oversample_y` | `int` | Parameter of the source C declaration. |
| `sub_x` | `float *` | Parameter of the source C declaration. |
| `sub_y` | `float *` | Parameter of the source C declaration. |
| `glyph` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_MakeGlyphBitmapSubpixelPrefilter ( const stbtt_fontinfo * info , unsigned char * output , int out_w , int out_h , int out_stride , float scale_x , float scale_y , float shift_x , float shift_y , int oversample_x , int oversample_y , float * sub_x , float * sub_y , int glyph )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_MakeGlyphBitmapSubpixelPrefilter(info := input_info; output := input_output; out_w := input_out_w; out_h := input_out_h; out_stride := input_out_stride; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; oversample_x := input_oversample_x; oversample_y := input_oversample_y; sub_x := input_sub_x; sub_y := input_sub_y; glyph := input_glyph)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:935](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L935)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe01a7618666fb74"></a>
## `stbtt_PackBegin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |
| `pixels` | `unsigned char *` | Parameter of the source C declaration. |
| `width` | `int` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |
| `stride_in_bytes` | `int` | Parameter of the source C declaration. |
| `padding` | `int` | Parameter of the source C declaration. |
| `alloc_context` | `void *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_PackBegin ( stbtt_pack_context * spc , unsigned char * pixels , int width , int height , int stride_in_bytes , int padding , void * alloc_context )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackBegin(spc := input_spc; pixels := input_pixels; width := input_width; height := input_height; stride_in_bytes := input_stride_in_bytes; padding := input_padding; alloc_context := input_alloc_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:592](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L592)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f5a045ed7289a027"></a>
## `stbtt_PackEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_PackEnd ( stbtt_pack_context * spc )
```

Initializes a packing context stored in the passed-in stbtt_pack_context. Future calls using this context will pack characters into the bitmap passed in here: a 1-channel bitmap that is width * height. stride_in_bytes is the distance from one row to the next (or 0 to mean they are packed tightly together). "padding" is the amount of padding to leave between each character (normally you want '1' for bitmaps you'll use as textures with bilinear filtering).

Returns 0 on failure, 1 on success.

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackEnd(spc := input_spc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L593) · [stb_truetype.h:603](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L603)


<a id="method-capi_c040ced8deb7e132"></a>
## `stbtt_PackFontRange`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |
| `fontdata` | `const unsigned char *` | Parameter of the source C declaration. |
| `font_index` | `int` | Parameter of the source C declaration. |
| `font_size` | `float` | Parameter of the source C declaration. |
| `first_unicode_char_in_range` | `int` | Parameter of the source C declaration. |
| `num_chars_in_range` | `int` | Parameter of the source C declaration. |
| `chardata_for_range` | `stbtt_packedchar *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_PackFontRange ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , float font_size , int first_unicode_char_in_range , int num_chars_in_range , stbtt_packedchar * chardata_for_range )
```

Cleans up the packing context and frees all memory.

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackFontRange(spc := input_spc; fontdata := input_fontdata; font_index := input_font_index; font_size := input_font_size; first_unicode_char_in_range := input_first_unicode_char_in_range; num_chars_in_range := input_num_chars_in_range; chardata_for_range := input_chardata_for_range)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:604](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L604) · [stb_truetype.h:608](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L608)


<a id="method-capi_953f8a6f064acbd9"></a>
## `stbtt_PackFontRanges`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |
| `fontdata` | `const unsigned char *` | Parameter of the source C declaration. |
| `font_index` | `int` | Parameter of the source C declaration. |
| `ranges` | `stbtt_pack_range *` | Parameter of the source C declaration. |
| `num_ranges` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_PackFontRanges ( stbtt_pack_context * spc , const unsigned char * fontdata , int font_index , stbtt_pack_range * ranges , int num_ranges )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackFontRanges(spc := input_spc; fontdata := input_fontdata; font_index := input_font_index; ranges := input_ranges; num_ranges := input_num_ranges)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:633](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L633)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1aabfbcccd96c88"></a>
## `stbtt_PackFontRangesGatherRects`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `ranges` | `stbtt_pack_range *` | Parameter of the source C declaration. |
| `num_ranges` | `int` | Parameter of the source C declaration. |
| `rects` | `stbrp_rect *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_PackFontRangesGatherRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackFontRangesGatherRects(spc := input_spc; info := input_info; ranges := input_ranges; num_ranges := input_num_ranges; rects := input_rects)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:667](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L667)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8280e185506b6a15"></a>
## `stbtt_PackFontRangesPackRects`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |
| `rects` | `stbrp_rect *` | Parameter of the source C declaration. |
| `num_rects` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_PackFontRangesPackRects ( stbtt_pack_context * spc , stbrp_rect * rects , int num_rects )
```

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackFontRangesPackRects(spc := input_spc; rects := input_rects; num_rects := input_num_rects)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:668](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L668)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e594ce634eeed8a3"></a>
## `stbtt_PackFontRangesRenderIntoRects`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `ranges` | `stbtt_pack_range *` | Parameter of the source C declaration. |
| `num_ranges` | `int` | Parameter of the source C declaration. |
| `rects` | `stbrp_rect *` | Parameter of the source C declaration. |

```c
STBTT_DEF int stbtt_PackFontRangesRenderIntoRects ( stbtt_pack_context * spc , const stbtt_fontinfo * info , stbtt_pack_range * ranges , int num_ranges , stbrp_rect * rects )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackFontRangesRenderIntoRects(spc := input_spc; info := input_info; ranges := input_ranges; num_ranges := input_num_ranges; rects := input_rects)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:669](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L669)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf3483946d7657a4"></a>
## `stbtt_PackSetOversampling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |
| `h_oversample` | `unsigned int` | Parameter of the source C declaration. |
| `v_oversample` | `unsigned int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_PackSetOversampling ( stbtt_pack_context * spc , unsigned int h_oversample , unsigned int v_oversample )
```

Creates character bitmaps from multiple ranges of characters stored in ranges. This will usually create a better-packed bitmap than multiple calls to stbtt_PackFontRange. Note that you can call this multiple times within a single PackBegin/PackEnd.

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackSetOversampling(spc := input_spc; h_oversample := input_h_oversample; v_oversample := input_v_oversample)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:634](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L634) · [stb_truetype.h:639](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L639)


<a id="method-capi_ee76426260126798"></a>
## `stbtt_PackSetSkipMissingCodepoints`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spc` | `stbtt_pack_context *` | Parameter of the source C declaration. |
| `skip` | `int` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_PackSetSkipMissingCodepoints ( stbtt_pack_context * spc , int skip )
```

Oversampling a font increases the quality by allowing higher-quality subpixel positioning, and is especially valuable at smaller text sizes.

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

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_PackSetSkipMissingCodepoints(spc := input_spc; skip := input_skip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:640](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L640) · [stb_truetype.h:655](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L655)


<a id="method-capi_fb7dd1bb3b3e8b53"></a>
## `stbtt_Rasterize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `stbtt__bitmap *` | Parameter of the source C declaration. |
| `flatness_in_pixels` | `float` | Parameter of the source C declaration. |
| `vertices` | `stbtt_vertex *` | Parameter of the source C declaration. |
| `num_verts` | `int` | Parameter of the source C declaration. |
| `scale_x` | `float` | Parameter of the source C declaration. |
| `scale_y` | `float` | Parameter of the source C declaration. |
| `shift_x` | `float` | Parameter of the source C declaration. |
| `shift_y` | `float` | Parameter of the source C declaration. |
| `x_off` | `int` | Parameter of the source C declaration. |
| `y_off` | `int` | Parameter of the source C declaration. |
| `invert` | `int` | Parameter of the source C declaration. |
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
STBTT_DEF void stbtt_Rasterize ( stbtt__bitmap * result , float flatness_in_pixels , stbtt_vertex * vertices , int num_verts , float scale_x , float scale_y , float shift_x , float shift_y , int x_off , int y_off , int invert , void * userdata )
```

rasterize a shape with quadratic beziers into a bitmap

**Native result:** `void`.

**Call shape:**

```lm2
text\font\stb\stbtt_Rasterize(result := input_result; flatness_in_pixels := input_flatness_in_pixels; vertices := input_vertices; num_verts := input_num_verts; scale_x := input_scale_x; scale_y := input_scale_y; shift_x := input_shift_x; shift_y := input_shift_y; x_off := input_x_off; y_off := input_y_off; invert := input_invert; userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:947](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L947) · [stb_truetype.h:948](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L948)


<a id="method-capi_24bd89dac92d4325"></a>
## `stbtt_ScaleForMappingEmToPixels`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `pixels` | `float` | Parameter of the source C declaration. |

```c
STBTT_DEF float stbtt_ScaleForMappingEmToPixels ( const stbtt_fontinfo * info , float pixels )
```

computes a scale factor to produce a font whose width is 'pixels' wide. Width is measured as the distance from the left-side-bearing to the right-side-bearing

**Native result:** `float`.

**Call shape:**

```lm2
text\font\stb\stbtt_ScaleForMappingEmToPixels(info := input_info; pixels := input_pixels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:771](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L771) · [stb_truetype.h:774](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L774)


<a id="method-capi_949ec7b55761d7bc"></a>
## `stbtt_ScaleForPixelHeight`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `pixels` | `float` | Parameter of the source C declaration. |

```c
STBTT_DEF float stbtt_ScaleForPixelHeight ( const stbtt_fontinfo * info , float pixels )
```

If you're going to perform multiple operations on the same character and you want a speed-up, call this function with the character you're going to process, then use glyph-based functions instead of the codepoint-based functions. Returns 0 if the character codepoint is not defined in the font.

///////////////////////////////////////////////////////////////////////////

CHARACTER PROPERTIES

**Native result:** `float`.

**Call shape:**

```lm2
text\font\stb\stbtt_ScaleForPixelHeight(info := input_info; pixels := input_pixels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:750](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L750) · [stb_truetype.h:762](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L762)


<a id="method-capi_424663d9156b1df2"></a>
## `stbtt_ScaleForPixelWidth`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `const stbtt_fontinfo *` | Parameter of the source C declaration. |
| `pixels` | `float` | Parameter of the source C declaration. |

```c
STBTT_DEF float stbtt_ScaleForPixelWidth ( const stbtt_fontinfo * info , float pixels )
```

computes a scale factor to produce a font whose "height" is 'pixels' tall. Height is measured as the distance from the highest ascender to the lowest descender; in other words, it's equivalent to calling stbtt_GetFontVMetrics and computing: scale = pixels / (ascent - descent) so if you prefer to measure height by the ascent only, use a similar calculation.

**Native result:** `float`.

**Call shape:**

```lm2
text\font\stb\stbtt_ScaleForPixelWidth(info := input_info; pixels := input_pixels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_truetype.h:763](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L763) · [stb_truetype.h:770](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h#L770)


<a id="method-capi_cb83e165e06122e7"></a>
## `stbvox_get_bounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `bounds` | `float [ 2 ] [ 3 ]` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_get_bounds ( stbvox_mesh_maker * mm , float bounds [ 2 ] [ 3 ] )
```

Sets the global coordinates for this chunk, such that (0,0,0) relative coordinates will be at (x,y,z) in global coordinates.

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_get_bounds(mm := input_mm; bounds := input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L481) · [stb_voxel_render.h:484](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L484)


<a id="method-capi_c23a3aa620f90f15"></a>
## `stbvox_get_buffer_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |

```c
STBVXDEC int stbvox_get_buffer_count ( stbvox_mesh_maker * mm )
```

Call this to set the buffer into which stbvox will write the mesh it creates. It can build more than one mesh in parallel (distinguished by the 'mesh' parameter), and each mesh can be made up of more than one buffer (distinguished by the 'slot' parameter).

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

**Native result:** `STBVXDEC int`.

**Call shape:**

```lm2
image\stb\stbvox_get_buffer_count(mm := input_mm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:364](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L364) · [stb_voxel_render.h:388](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L388)


<a id="method-capi_cad5b81aac518059"></a>
## `stbvox_get_buffer_size_per_quad`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `slot` | `int` | Parameter of the source C declaration. |

```c
STBVXDEC int stbvox_get_buffer_size_per_quad ( stbvox_mesh_maker * mm , int slot )
```

Returns the number of buffers needed per mesh as described above.

**Native result:** `STBVXDEC int`.

**Call shape:**

```lm2
image\stb\stbvox_get_buffer_size_per_quad(mm := input_mm; slot := input_slot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:389](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L389) · [stb_voxel_render.h:391](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L391)


<a id="method-capi_9323da8a4d91dc5f"></a>
## `stbvox_get_fragment_shader`

### Arguments

No arguments.

```c
STBVXDEC char * stbvox_get_fragment_shader ( void )
```

Returns the (currently GLSL-only) vertex shader.

**Native result:** `STBVXDEC char *`.

**Call shape:**

```lm2
image\stb\stbvox_get_fragment_shader()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stb_voxel_render.h:517](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L517) · [stb_voxel_render.h:519](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L519)


<a id="method-capi_6e1739c7604a1c10"></a>
## `stbvox_get_fragment_shader_alpha_only`

### Arguments

No arguments.

```c
STBVXDEC char * stbvox_get_fragment_shader_alpha_only ( void )
```

Returns the (currently GLSL-only) fragment shader. You can override the lighting and fogging calculations by appending data to the end of these; see the #define documentation for more information.

**Native result:** `STBVXDEC char *`.

**Call shape:**

```lm2
image\stb\stbvox_get_fragment_shader_alpha_only()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stb_voxel_render.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L520) · [stb_voxel_render.h:525](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L525)


<a id="method-capi_47a5add2bf4f4318"></a>
## `stbvox_get_input_description`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |

```c
STBVXDEC stbvox_input_description * stbvox_get_input_description ( stbvox_mesh_maker * mm )
```

Selects which mesh the mesher will output to (see previous function) if the input doesn't specify a per-voxel selector. (I doubt this is useful, but it's here just in case.)

**Native result:** `STBVXDEC stbvox_input_description *`.

**Call shape:**

```lm2
image\stb\stbvox_get_input_description(mm := input_mm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:398](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L398) · [stb_voxel_render.h:402](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L402)


<a id="method-capi_894c56fd76f583d9"></a>
## `stbvox_get_quad_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `mesh` | `int` | Parameter of the source C declaration. |

```c
STBVXDEC int stbvox_get_quad_count ( stbvox_mesh_maker * mm , int mesh )
```

Call this function to create mesh data for the currently configured set of input data. This appends to the currently configured mesh output buffer. Returns 1 on success. If there is not enough room in the buffer, it outputs as much as it can, and returns 0; you need to switch output buffers (either by calling stbvox_set_buffer to set new buffers, or by copying the data out and calling stbvox_reset_buffers), and then call this function again without changing any of the input parameters.

Note that this function appends; you can call it multiple times to
build a single mesh. For example, caveview uses chunks that are
32x32x255, but builds the mesh for it by processing 32x32x16 at atime
(this is faster as it is reuses the same 34x34x18 input buffers rather
than needing 34x34x257 input buffers).

Once you're done creating a mesh into a given buffer,
consider the following functions:

**Native result:** `STBVXDEC int`.

**Call shape:**

```lm2
image\stb\stbvox_get_quad_count(mm := input_mm; mesh := input_mesh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:447](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L447) · [stb_voxel_render.h:464](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L464)


<a id="method-capi_33173954bd4faaad"></a>
## `stbvox_get_transform`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `transform` | `float [ 3 ] [ 3 ]` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_get_transform ( stbvox_mesh_maker * mm , float transform [ 3 ] [ 3 ] )
```

Returns the bounds for the mesh in global coordinates. Use this for e.g. frustum culling the mesh. @BUG: this just uses the values from stbvox_set_input_range(), so if you build by appending multiple values, this will be wrong, and you need to set stbvox_set_input_range() to the full size. Someday this will switch to tracking the actual bounds of the *mesh*, though.

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_get_transform(mm := input_mm; transform := input_transform)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:485](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L485) · [stb_voxel_render.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L492)


<a id="method-capi_4e6ed1e86da81520"></a>
## `stbvox_get_uniform_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `info` | `stbvox_uniform_info *` | Parameter of the source C declaration. |
| `uniform` | `int` | Parameter of the source C declaration. |

```c
STBVXDEC int stbvox_get_uniform_info ( stbvox_uniform_info * info , int uniform )
```

**Native result:** `STBVXDEC int`.

**Call shape:**

```lm2
image\stb\stbvox_get_uniform_info(info := input_info; uniform := input_uniform)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L532)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f74867018c1588ee"></a>
## `stbvox_get_vertex_shader`

### Arguments

No arguments.

```c
STBVXDEC char * stbvox_get_vertex_shader ( void )
```

Call this function if you're done with the current output buffer but want to reuse it (e.g. you're done appending with stbvox_make_mesh and you've copied the data out to your graphics API so can reuse the buffer).

///////////////////////////////////////////////////////////////////////////

RENDERING

**Native result:** `STBVXDEC char *`.

**Call shape:**

```lm2
image\stb\stbvox_get_vertex_shader()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stb_voxel_render.h:506](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L506) · [stb_voxel_render.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L516)


<a id="method-capi_96928e739589ca31"></a>
## `stbvox_init_mesh_maker`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_init_mesh_maker ( stbvox_mesh_maker * mm )
```

///////////////////////////////////////////////////////////////////////////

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

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_init_mesh_maker(mm := input_mm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:247](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L247) · [stb_voxel_render.h:358](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L358)


<a id="method-capi_48c07bffc0480c33"></a>
## `stbvox_make_mesh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |

```c
STBVXDEC int stbvox_make_mesh ( stbvox_mesh_maker * mm )
```

This sets the range of values in the 3D array for the voxels that the mesh generator will convert. The lower values are inclusive, the higher values are exclusive, so (0,0,0) to (16,16,16) generates mesh data associated with voxels up to (15,15,15) but no higher.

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

**Native result:** `STBVXDEC int`.

**Call shape:**

```lm2
image\stb\stbvox_make_mesh(mm := input_mm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:416](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L416) · [stb_voxel_render.h:446](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L446)


<a id="method-capi_352cb68408eab05c"></a>
## `stbvox_reset_buffers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_reset_buffers ( stbvox_mesh_maker * mm )
```

Returns the 'transform' data for the shader uniforms. It is your job to set this to the shader before drawing the mesh. It is the only uniform that needs to change per-mesh. Note that it is not a 3x3 matrix, but rather a scale to decode fixed point numbers as floats, a translate from relative to global space, and a special translation for texture coordinate generation that avoids floating-point precision issues. @TODO: currently we add the global translation to the vertex, than multiply by modelview, but this means if camera location and vertex are far from the origin, we lose precision. Need to make a special modelview with the translation (or some of it) factored out to avoid this.

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_reset_buffers(mm := input_mm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:493](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L493) · [stb_voxel_render.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L505)


<a id="method-capi_1ff5891f545ded51"></a>
## `stbvox_set_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `mesh` | `int` | Parameter of the source C declaration. |
| `slot` | `int` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_set_buffer ( stbvox_mesh_maker * mm , int mesh , int slot , void * buffer , size_t len )
```

Call this function to initialize a mesh-maker context structure used to build meshes. You should have one context per thread that's building meshes.

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_set_buffer(mm := input_mm; mesh := input_mesh; slot := input_slot; buffer := input_buffer; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:359](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L359) · [stb_voxel_render.h:363](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L363)


<a id="method-capi_e807f3f0c7e7629b"></a>
## `stbvox_set_default_mesh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `mesh` | `int` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_set_default_mesh ( stbvox_mesh_maker * mm , int mesh )
```

Returns how much of a given buffer will get used per quad. This allows you to choose correct relative sizes for each buffer, although the values are fixed based on the configuration you've selected at compile time, and the details are described in stbvox_set_buffer.

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_set_default_mesh(mm := input_mm; mesh := input_mesh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:392](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L392) · [stb_voxel_render.h:397](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L397)


<a id="method-capi_8bb6498540afc200"></a>
## `stbvox_set_input_range`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `x0` | `int` | Parameter of the source C declaration. |
| `y0` | `int` | Parameter of the source C declaration. |
| `z0` | `int` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `z1` | `int` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_set_input_range ( stbvox_mesh_maker * mm , int x0 , int y0 , int z0 , int x1 , int y1 , int z1 )
```

This sets the stride between successive elements of the 3D arrays in the stbvox_input_description. Z values are always stored consecutively. (The preferred coordinate system for stbvox is X right, Y forwards, Z up.)

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_set_input_range(mm := input_mm; x0 := input_x0; y0 := input_y0; z0 := input_z0; x1 := input_x1; y1 := input_y1; z1 := input_z1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:411](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L411) · [stb_voxel_render.h:415](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L415)


<a id="method-capi_5f1ff31e3abe52cd"></a>
## `stbvox_set_input_stride`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `x_stride_in_elements` | `int` | Parameter of the source C declaration. |
| `y_stride_in_elements` | `int` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_set_input_stride ( stbvox_mesh_maker * mm , int x_stride_in_elements , int y_stride_in_elements )
```

This function call returns a pointer to the stbvox_input_description part of stbvox_mesh_maker (which you should otherwise treat as opaque). You zero this structure, then fill out the relevant pointers to the data describing your voxel object/world.

See further documentation at the description of stbvox_input_description below.

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_set_input_stride(mm := input_mm; x_stride_in_elements := input_x_stride_in_elements; y_stride_in_elements := input_y_stride_in_elements)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:403](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L403) · [stb_voxel_render.h:410](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L410)


<a id="method-capi_7a680001d3816fa5"></a>
## `stbvox_set_mesh_coordinates`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mm` | `stbvox_mesh_maker *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `z` | `int` | Parameter of the source C declaration. |

```c
STBVXDEC void stbvox_set_mesh_coordinates ( stbvox_mesh_maker * mm , int x , int y , int z )
```

Returns the number of quads in the mesh currently generated by mm. This is the sum of all consecutive stbvox_make_mesh runs appending to the same buffer. 'mesh' distinguishes between the multiple user meshes available via 'selector' or stbvox_set_default_mesh.

Typically you use this function when you're done building the mesh
and want to record how to draw it.

Note that there are no index buffers; the data stored in the buffers
should be drawn as quads (e.g. with GL_QUAD); if your API does not
support quads, you can create a single index buffer large enough to
draw your largest vertex buffer, and reuse it for every rendering.
(Note that if you use 32-bit indices, you'll use 24 bytes of bandwidth
per quad, more than the 20 bytes for the vertex/face mesh data.)

**Native result:** `STBVXDEC void`.

**Call shape:**

```lm2
image\stb\stbvox_set_mesh_coordinates(mm := input_mm; x := input_x; y := input_y; z := input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_voxel_render.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L465) · [stb_voxel_render.h:480](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L480)


<a id="method-capi_106a58ff7d7712fd"></a>
## `strkey`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int` | Parameter of the source C declaration. |

```c
char * strkey ( int n )
```

**Native result:** `char *`.

**Call shape:**

```lm2
image\stb\strkey(n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stb_ds.h:1672](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L1672)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
