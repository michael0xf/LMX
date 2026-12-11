# documents:gumbo — method reference

Pinned source version: `v0.10.1`. License: Apache-2.0.

<a id="example"></a>
## LMX example · `gumbo_string_equals`

Two text slices occupy different addresses. Each holds the three bytes `abc`. Set both `GumboStringPiece` lengths to 3.

```lm2
SameText:
    @document\markup\gumbo\const_GumboStringPiece: first
    @document\markup\gumbo\const_GumboStringPiece: second
    return: native_bool
    run:
        return: document\markup\gumbo\gumbo_string_equals(first second)
```

The comparison returns true because the lengths and contents match.

[`gumbo_string_equals`](#method-capi_cafcbfab56552dae)

## Practical examples

- [Read an attribute from a repaired HTML tree](#scenario-more_data_gumbo_html)

## Function examples

[`gumbo_tag_enum`](#worked-capi_1e16ec3fea535930)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_be734616003b04fd"></a>
## `gumbo_destroy_output`

Release the memory used for the parse tree & parse errors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_GumboOptions` | HTML parser options, including matching allocation callbacks for creation and destruction. † |
| `output` | `@GumboOutput` | HTML parser result containing the parsed document tree and reported errors. † |

```c
void gumbo_destroy_output ( const GumboOptions * options , GumboOutput * output )
```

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

Supply an HTML file. Example license — Apache-2.0.

**Call shape [`gumbo_destroy_output`](../document.lm2#L68574):**

```lm2
document\markup\gumbo\gumbo_destroy_output(input_options input_output)
```

**C implementation:** [parser.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4177)

Source: [gumbo.h:664](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L664) · [gumbo.h:665](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L665) · [get_title.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/gumbo/examples/get_title.c#L91)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_destroy_output](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L665)


<a id="method-capi_ae6679635bb5e163"></a>
## `gumbo_get_attribute`

Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists. This uses a case-insensitive match, as HTML is case-insensitive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attrs` | `@const_GumboVector` | Attribute-pointer vector of the HTML element being inspected. † |
| `name` | `const_char_ptr` | HTML attribute name to look up. † |

**LMX result type:** `@GumboAttribute`.

```c
GumboAttribute * gumbo_get_attribute ( const GumboVector * attrs , const char * name )
```

**Native result:** `GumboAttribute *`.

**Call shape [`gumbo_get_attribute`](../document.lm2#L68588):**

```lm2
document\markup\gumbo\gumbo_get_attribute(input_attrs input_name)
```

**C implementation:** [attribute.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fattribute.c&lang=en#line-28)

Source: [gumbo.h:280](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L280) · [gumbo.h:285](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L285)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_get_attribute](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L285)


<a id="method-capi_dd70a688154d68a9"></a>
## `gumbo_normalize_svg_tagname`

Fixes the case of SVG elements that are not all lowercase. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tagname` | `@const_GumboStringPiece` | Original bounded SVG tag-name text to normalize to its canonical capitalization. † |

**LMX result type:** `const_char_ptr`.

```c
const char * gumbo_normalize_svg_tagname ( const GumboStringPiece * tagname )
```

**Native result:** `const char *`.

**Call shape [`gumbo_normalize_svg_tagname`](../document.lm2#L68634):**

```lm2
document\markup\gumbo\gumbo_normalize_svg_tagname(input_tagname)
```

<details>
<summary>Details from the library documentation</summary>

Fixes the case of SVG elements that are not all lowercase. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer. Instead, we provide this helper function that clients can use to rename SVG tags as appropriate. Returns the case-normalized SVG tagname if a replacement is found, or NULL if no normalization is called for. The return value is static data and owned by the library.

</details>

**C implementation:** [parser.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-1671)

Source: [gumbo.h:186](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L186) · [gumbo.h:198](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L198)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_normalize_svg_tagname](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L198)


<a id="method-capi_0e1e4b31c44256f7"></a>
## `gumbo_normalized_tagname`

Returns the normalized (usually all-lowercased, except for foreign content) tag name for an GumboTag enum. Return value is static data owned by the library.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `GumboTag` | Recognized HTML tag enumeration whose canonical name is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * gumbo_normalized_tagname ( GumboTag tag )
```

**Native result:** `const char *`.

**Call shape [`gumbo_normalized_tagname`](../document.lm2#L68458):**

```lm2
document\markup\gumbo\gumbo_normalized_tagname(input_tag)
```

**C implementation:** [tag.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-35)

Source: [gumbo.h:167](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L167) · [gumbo.h:172](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L172)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_normalized_tagname](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L172)


<a id="method-capi_c9ebbb232ddc24bc"></a>
## `gumbo_parse`

Parses a buffer of UTF8 text into an GumboNode parse tree. The buffer must live at least as long as the parse tree, as some fields (eg. original_text) point directly into the original buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_char_ptr` | Input HTML text to parse into the document tree. † |

**LMX result type:** `@GumboOutput`.

```c
GumboOutput * gumbo_parse ( const char * buffer )
```

**Native result:** `GumboOutput *`.

**Call shape [`gumbo_parse`](../document.lm2#L68510):**

```lm2
document\markup\gumbo\gumbo_parse(input_buffer)
```

<details>
<summary>Details from the library documentation</summary>

This doesn't support buffers longer than 4 gigabytes.

</details>

**C implementation:** [parser.c:4066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4066)

Source: [gumbo.h:648](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L648) · [gumbo.h:655](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L655)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_parse](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L655)

<a id="scenario-more_data_gumbo_html"></a>
**Read an attribute from a repaired HTML tree**

Parse HTML without explicit html or body elements. Gumbo inserts those elements according to HTML rules and exposes the resulting tree’s attributes.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_gumbo.lm2"

GumboHtml:
    return: int
    run:
        @document\markup\gumbo\GumboOutput: output document\markup\gumbo_parse("<p id='notice'>A&amp;B</p>")
        Standard\assert(output != 0 && output\root\v\element\tag = GumboNative\GUMBO_TAG_HTML())
        @GumboNative\Node: body (cast: (@GumboNative\Node) output\root\v\element\children\data[1])
        @GumboNative\Node: paragraph (cast: (@GumboNative\Node) body\v\element\children\data[0])
        @GumboNative\Node: text (cast: (@GumboNative\Node) paragraph\v\element\children\data[0])
        Standard\assert(body\v\element\tag = GumboNative\GUMBO_TAG_BODY() && paragraph\v\element\tag = GumboNative\GUMBO_TAG_P())
        @document\markup\gumbo\GumboAttribute: id document\markup\gumbo_get_attribute(@paragraph\v\element\attributes, "id")
        Standard\assert(id != 0 && Standard\strcmp(id\value, "notice") = 0)
        Standard\assert(text\type = GumboNative\GUMBO_NODE_TEXT() && Standard\strcmp(text\v\text\text, "A&B") = 0)
        document\markup\gumbo_destroy_output(GumboNative\defaultOptions(), output)
        Standard\puts("paragraph notice: A&B")
        return: 0
```

Find the paragraph and check id=notice and the text A&B after expanding &amp;. Release the output tree and all strings it owns together.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_gumbo_html.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_gumbo_html.lm3&lang=en&ref=main#line-1)


<a id="method-capi_53d532c4109be566"></a>
## `gumbo_parse_with_options`

Extended version of gumbo_parse that takes an explicit options structure, buffer, and length.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@const_GumboOptions` | HTML parser options, including matching allocation callbacks for creation and destruction. † |
| `buffer` | `const_char_ptr` | Input HTML text to parse into the document tree. † |
| `buffer_length` | `size_t` | Length or extent of the data referenced by `buffer`. † |

**LMX result type:** `@GumboOutput`.

```c
GumboOutput * gumbo_parse_with_options ( const GumboOptions * options , const char * buffer , size_t buffer_length )
```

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

Supply an HTML file. Example license — Apache-2.0.

**Call shape [`gumbo_parse_with_options`](../document.lm2#L68562):**

```lm2
document\markup\gumbo\gumbo_parse_with_options(input_options input_buffer input_buffer_length)
```

**C implementation:** [parser.c:4071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=en#line-4071)

Source: [gumbo.h:657](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L657) · [gumbo.h:661](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L661) · [get_title.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/gumbo/examples/get_title.c#L87)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_parse_with_options](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L661)


<a id="method-capi_cafcbfab56552dae"></a>
## `gumbo_string_equals`

Compares two GumboStringPieces, and returns true if they're equal or false otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `@const_GumboStringPiece` | One of the two bounded string pieces compared for equality. † |
| `str2` | `@const_GumboStringPiece` | One of the two bounded string pieces compared for equality. † |

**LMX result type:** `native_bool`.

```c
bool gumbo_string_equals ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )
```

**Native result:** `bool`.

**Call shape [`gumbo_string_equals`](../document.lm2#L68614):**

```lm2
document\markup\gumbo\gumbo_string_equals(input_str1 input_str2)
```

**C implementation:** [string_piece.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=en#line-30)

Source: [gumbo.h:99](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L99) · [gumbo.h:103](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L103)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_string_equals](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L103)


<a id="method-capi_b28737df7f011191"></a>
## `gumbo_string_equals_ignore_case`

Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `@const_GumboStringPiece` | One of the two bounded string pieces compared for equality. † |
| `str2` | `@const_GumboStringPiece` | One of the two bounded string pieces compared for equality. † |

**LMX result type:** `native_bool`.

```c
bool gumbo_string_equals_ignore_case ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )
```

**Native result:** `bool`.

**Call shape [`gumbo_string_equals_ignore_case`](../document.lm2#L68621):**

```lm2
document\markup\gumbo\gumbo_string_equals_ignore_case(input_str1 input_str2)
```

**C implementation:** [string_piece.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=en#line-36)

Source: [gumbo.h:106](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L106) · [gumbo.h:110](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L110)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_string_equals_ignore_case](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L110)


<a id="method-capi_1e16ec3fea535930"></a>
## `gumbo_tag_enum`

Converts a tag name string (which may be in upper or mixed case) to a tag enum. The `tag` version expects `tagname` to be NULL-terminated

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tagname` | `const_char_ptr` | Tag-name text to map to a recognized HTML tag enumeration. † |

**LMX result type:** `GumboTag`.

```c
GumboTag gumbo_tag_enum ( const char * tagname )
```

**Native result:** `GumboTag`.

**Call shape [`gumbo_tag_enum`](../document.lm2#L68521):**

```lm2
document\markup\gumbo\gumbo_tag_enum(input_tagname)
```

<a id="worked-capi_1e16ec3fea535930"></a>
**LMX example · `gumbo_tag_enum`**

Collect the inputs of `gumbo_tag_enum` in one method description.

```lm2
ReadGumboTagEnum:
    const_char_ptr: tagname
    return: document\markup\gumbo\GumboTag
    run:
        return: document\markup\gumbo\gumbo_tag_enum(tagname)
```

Calling `run` yields a `GumboTag` value that another method of the same input type can receive.

**C implementation:** [tag.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-93)

Source: [gumbo.h:200](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L200) · [gumbo.h:204](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L204)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_tag_enum](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L204)


<a id="method-capi_7888b70b8f37675f"></a>
## `gumbo_tag_from_original_text`

Extracts the tag name from the original_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately. The tag name is in the original case and shares a buffer with the original text, to simplify memory management. Behavior is undefined if a string-piece that doesn't represent an HTML tag (<tagname> or </tagname>) is passed in. If the string piece is completely empty (NULL data pointer), then this function will exit successfully as a no-op.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `@GumboStringPiece` | In/out source span narrowed from the original markup to its tag name. † |

```c
void gumbo_tag_from_original_text ( GumboStringPiece * text )
```

**Native result:** `void`.

**Call shape [`gumbo_tag_from_original_text`](../document.lm2#L68601):**

```lm2
document\markup\gumbo\gumbo_tag_from_original_text(input_text)
```

**C implementation:** [tag.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-40)

Source: [gumbo.h:174](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L174) · [gumbo.h:184](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L184)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_tag_from_original_text](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L184)


<a id="method-capi_b63b50c074d02711"></a>
## `gumbo_tagn_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tagname` | `const_char_ptr` | Tag-name text to map to a recognized HTML tag enumeration. † |
| `length` | `uint` | Tag-name length in bytes. † |

**LMX result type:** `GumboTag`.

```c
GumboTag gumbo_tagn_enum ( const char * tagname , unsigned int length )
```

**Native result:** `GumboTag`.

**Call shape [`gumbo_tagn_enum`](../document.lm2#L68533):**

```lm2
document\markup\gumbo\gumbo_tagn_enum(input_tagname input_length)
```

**C implementation:** [tag.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=en#line-80)

Source: [gumbo.h:205](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L205)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_tagn_enum](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L205)


<a id="method-capi_2671948aec07e0bd"></a>
## `gumbo_vector_index_of`

Returns the first index at which an element appears in this vector (testing by pointer equality), or -1 if it never does.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@GumboVector` | Pointer vector in which the element address is sought. † |
| `element` | `const_void_ptr` | Element address searched for by pointer identity. † |

**LMX result type:** `int`.

```c
int gumbo_vector_index_of ( GumboVector * vector , const void * element )
```

**Native result:** `int`.

**Call shape [`gumbo_vector_index_of`](../document.lm2#L68547):**

```lm2
document\markup\gumbo\gumbo_vector_index_of(input_vector input_element)
```

**C implementation:** [vector.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fvector.c&lang=en#line-85)

Source: [gumbo.h:138](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L138) · [gumbo.h:142](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L142)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: gumbo: gumbo_vector_index_of](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L142)
