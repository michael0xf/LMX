# documents:gumbo — method reference

Pinned source version: `v0.10.1`. License: Apache-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_be734616003b04fd"></a>
## `gumbo_destroy_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `c.lmx_documents_gumbo_readonly_GumboOptions_95e5be4ac0` | — |
| `output` | `@c.GumboOutput` | — |

```c
void gumbo_destroy_output ( const GumboOptions * options , GumboOutput * output )
```

Release the memory used for the parse tree & parse errors.

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  read_file(fp, &input, &input_length);
  GumboOutput* output = gumbo_parse_with_options(
      &kGumboDefaultOptions, input, input_length);
  const char* title = find_title(output->root);
  printf("%s\n", title);
  gumbo_destroy_output(&kGumboDefaultOptions, output);
  free(input);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: HTML-файл пользователя.

**Call shape [`gumbo_destroy_output`](../document.lm2#L62220):**

```lm2
document\markup\gumbo\gumbo_destroy_output(input_options input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:664](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L664) · [gumbo.h:665](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L665) · [get_title.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/gumbo/examples/get_title.c#L91)


<a id="method-capi_ae6679635bb5e163"></a>
## `gumbo_get_attribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attrs` | `c.lmx_documents_gumbo_readonly_GumboVector_8e434446de` | — |
| `name` | `c.lmx_documents_gumbo_readonly_char_c9efee4f16` | — |

```c
GumboAttribute * gumbo_get_attribute ( const GumboVector * attrs , const char * name )
```

Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists. This uses a case-insensitive match, as HTML is case-insensitive.

**Native result:** `GumboAttribute *`.

**Call shape [`gumbo_get_attribute`](../document.lm2#L62234):**

```lm2
document\markup\gumbo\gumbo_get_attribute(input_attrs input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:280](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L280) · [gumbo.h:285](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L285)


<a id="method-capi_dd70a688154d68a9"></a>
## `gumbo_normalize_svg_tagname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tagname` | `c.lmx_documents_gumbo_readonly_GumboStringPiece_cd53162408` | — |

```c
const char * gumbo_normalize_svg_tagname ( const GumboStringPiece * tagname )
```

Fixes the case of SVG elements that are not all lowercase. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer. Instead, we provide this helper function that clients can use to rename SVG tags as appropriate. Returns the case-normalized SVG tagname if a replacement is found, or NULL if no normalization is called for. The return value is static data and owned by the library.

**Native result:** `const char *`.

**Call shape [`gumbo_normalize_svg_tagname`](../document.lm2#L62170):**

```lm2
document\markup\gumbo\gumbo_normalize_svg_tagname(input_tagname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:186](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L186) · [gumbo.h:198](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L198)


<a id="method-capi_0e1e4b31c44256f7"></a>
## `gumbo_normalized_tagname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `c.GumboTag` | — |

```c
const char * gumbo_normalized_tagname ( GumboTag tag )
```

Returns the normalized (usually all-lowercased, except for foreign content) tag name for an GumboTag enum. Return value is static data owned by the library.

**Native result:** `const char *`.

**Call shape [`gumbo_normalized_tagname`](../document.lm2#L62137):**

```lm2
document\markup\gumbo\gumbo_normalized_tagname(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:167](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L167) · [gumbo.h:172](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L172)


<a id="method-capi_c9ebbb232ddc24bc"></a>
## `gumbo_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `c.lmx_documents_gumbo_readonly_char_c9efee4f16` | — |

```c
GumboOutput * gumbo_parse ( const char * buffer )
```

Parses a buffer of UTF8 text into an GumboNode parse tree. The buffer must live at least as long as the parse tree, as some fields (eg. original_text) point directly into the original buffer.

This doesn't support buffers longer than 4 gigabytes.

**Native result:** `GumboOutput *`.

**Call shape [`gumbo_parse`](../document.lm2#L62182):**

```lm2
document\markup\gumbo\gumbo_parse(input_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:648](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L648) · [gumbo.h:655](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L655)


<a id="method-capi_53d532c4109be566"></a>
## `gumbo_parse_with_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `c.lmx_documents_gumbo_readonly_GumboOptions_95e5be4ac0` | — |
| `buffer` | `c.lmx_documents_gumbo_readonly_char_c9efee4f16` | — |
| `buffer_length` | `size_t` | — |

```c
GumboOutput * gumbo_parse_with_options ( const GumboOptions * options , const char * buffer , size_t buffer_length )
```

Extended version of gumbo_parse that takes an explicit options structure, buffer, and length.

**Native result:** `GumboOutput *`.

**Upstream usage excerpt:**

```c
  }

  char* input;
  int input_length;
  read_file(fp, &input, &input_length);
  GumboOutput* output = gumbo_parse_with_options(
      &kGumboDefaultOptions, input, input_length);
  const char* title = find_title(output->root);
  printf("%s\n", title);
  gumbo_destroy_output(&kGumboDefaultOptions, output);
  free(input);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: HTML-файл пользователя.

**Call shape [`gumbo_parse_with_options`](../document.lm2#L62208):**

```lm2
document\markup\gumbo\gumbo_parse_with_options(input_options input_buffer input_buffer_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:657](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L657) · [gumbo.h:661](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L661) · [get_title.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/gumbo/examples/get_title.c#L87)


<a id="method-capi_cafcbfab56552dae"></a>
## `gumbo_string_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `c.lmx_documents_gumbo_readonly_GumboStringPiece_cd53162408` | — |
| `str2` | `c.lmx_documents_gumbo_readonly_GumboStringPiece_cd53162408` | — |

```c
bool gumbo_string_equals ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )
```

Compares two GumboStringPieces, and returns true if they're equal or false otherwise.

**Native result:** `bool`.

**Call shape [`gumbo_string_equals`](../document.lm2#L62150):**

```lm2
document\markup\gumbo\gumbo_string_equals(input_str1 input_str2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:99](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L99) · [gumbo.h:103](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L103)


<a id="method-capi_b28737df7f011191"></a>
## `gumbo_string_equals_ignore_case`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `c.lmx_documents_gumbo_readonly_GumboStringPiece_cd53162408` | — |
| `str2` | `c.lmx_documents_gumbo_readonly_GumboStringPiece_cd53162408` | — |

```c
bool gumbo_string_equals_ignore_case ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )
```

Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise.

**Native result:** `bool`.

**Call shape [`gumbo_string_equals_ignore_case`](../document.lm2#L62157):**

```lm2
document\markup\gumbo\gumbo_string_equals_ignore_case(input_str1 input_str2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:106](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L106) · [gumbo.h:110](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L110)


<a id="method-capi_1e16ec3fea535930"></a>
## `gumbo_tag_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tagname` | `c.lmx_documents_gumbo_readonly_char_c9efee4f16` | — |

```c
GumboTag gumbo_tag_enum ( const char * tagname )
```

Converts a tag name string (which may be in upper or mixed case) to a tag enum. The `tag` version expects `tagname` to be NULL-terminated

**Native result:** `GumboTag`.

**Call shape [`gumbo_tag_enum`](../document.lm2#L62193):**

```lm2
document\markup\gumbo\gumbo_tag_enum(input_tagname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:200](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L200) · [gumbo.h:204](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L204)


<a id="method-capi_7888b70b8f37675f"></a>
## `gumbo_tag_from_original_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `@c.GumboStringPiece` | — |

```c
void gumbo_tag_from_original_text ( GumboStringPiece * text )
```

Extracts the tag name from the original_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately. The tag name is in the original case and shares a buffer with the original text, to simplify memory management. Behavior is undefined if a string-piece that doesn't represent an HTML tag (<tagname> or </tagname>) is passed in. If the string piece is completely empty (NULL data pointer), then this function will exit successfully as a no-op.

**Native result:** `void`.

**Call shape [`gumbo_tag_from_original_text`](../document.lm2#L62273):**

```lm2
document\markup\gumbo\gumbo_tag_from_original_text(input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:174](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L174) · [gumbo.h:184](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L184)


<a id="method-capi_b63b50c074d02711"></a>
## `gumbo_tagn_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tagname` | `c.lmx_documents_gumbo_readonly_char_c9efee4f16` | — |
| `length` | `unsigned` | — |

```c
GumboTag gumbo_tagn_enum ( const char * tagname , unsigned int length )
```

**Native result:** `GumboTag`.

**Call shape [`gumbo_tagn_enum`](../document.lm2#L62246):**

```lm2
document\markup\gumbo\gumbo_tagn_enum(input_tagname input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:205](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2671948aec07e0bd"></a>
## `gumbo_vector_index_of`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@c.GumboVector` | — |
| `element` | `c.lmx_documents_gumbo_readonly_void_5b3434fd67` | — |

```c
int gumbo_vector_index_of ( GumboVector * vector , const void * element )
```

Returns the first index at which an element appears in this vector (testing by pointer equality), or -1 if it never does.

**Native result:** `int`.

**Call shape [`gumbo_vector_index_of`](../document.lm2#L62260):**

```lm2
document\markup\gumbo\gumbo_vector_index_of(input_vector input_element)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gumbo.h:138](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L138) · [gumbo.h:142](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L142)
