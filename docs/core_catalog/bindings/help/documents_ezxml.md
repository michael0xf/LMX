# documents:ezxml — method reference

Pinned source version: `0.8.6`. License: MIT.

<a id="example"></a>
## LMX example · `ezxml_attr`

Look up attribute `id` on `<root/>` using a C string for the name. The document has no default attributes.

```lm2
OptionalIdentifier:
    document\markup\ezxml\ezxml_t: root
    const_char_ptr: attribute
    return: const_char_ptr
    run:
        return: document\markup\ezxml\ezxml_attr(root attribute)
```

The null result distinguishes a missing attribute from an explicit empty string.

[`ezxml_attr`](#method-capi_d40db43917262b03)

## Practical examples

- [Build an XML tree and preserve its text](#scenario-data_ezxml_roundtrip)

## Function examples

[`ezxml_child`](#worked-capi_992928b90745f64e) · [`ezxml_cut`](#worked-capi_23e3cb58bf89e52b) · [`ezxml_parse_file`](#worked-capi_465a455d60beba97)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_5e5993d402406093"></a>
## `ezxml_add_child`

Adds a child tag. off is the offset of the child tag relative to the start of the parent tag's character content. Returns the child tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `name` | `const_char_ptr` | Element tag name to create or look up. † |
| `off` | `size_t` | Byte offset within the parent's text at which the child element is inserted. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_add_child ( ezxml_t xml , const char * name , size_t off )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_add_child`](../document.lm2#L68300):**

```lm2
document\markup\ezxml\ezxml_add_child(input_xml input_name input_off)
```

**C implementation:** [ezxml.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-892)

Source: [ezxml.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L890) · [ezxml.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L124) · [ezxml.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L126)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)

<a id="scenario-data_ezxml_roundtrip"></a>
**Build an XML tree and preserve its text**

Create a note element with an attribute and a title child. Serialization escapes the text ampersand as `&amp;`; parsing and writing it again should preserve the document.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

EzxmlRoundtrip:
    return: int
    run:
        []char: rootName "note\0"
        []char: idKey "id\0"
        []char: idValue "7\0"
        []char: titleName "title\0"
        []char: titleText "A & B\0"
        []char: expectedBytes "<note id=\"7\"><title>A &amp; B</title></note>\0"
        const_char_ptr: expected @expectedBytes[0]
        document\markup\ezxml\ezxml_t: root document\markup\ezxml_new(@rootName[0])
        Standard\assert(root != 0)
        Standard\assert(document\markup\ezxml_set_attr(root, @idKey[0], @idValue[0]) = root)
        document\markup\ezxml\ezxml_t: title document\markup\ezxml_add_child(root, @titleName[0], 0)
        Standard\assert(title != 0)
        Standard\assert(document\markup\ezxml_set_txt(title, @titleText[0]) = title)
        @char: encoded document\markup\ezxml_toxml(root)
        Standard\assert(encoded != 0 && Standard\strcmp(encoded, expected) = 0)
        document\markup\ezxml\ezxml_t: restored document\markup\ezxml_parse_str(encoded, Standard\strlen(encoded))
        Standard\assert(restored != 0)
        const_char_ptr: error document\markup\ezxml_error(restored)
        Standard\assert(error[0] = 0)
        Standard\assert(Standard\strcmp(document\markup\ezxml_attr(restored, @idKey[0]), "7") = 0)
        @char: again document\markup\ezxml_toxml(restored)
        Standard\assert(again != 0 && Standard\strcmp(again, expected) = 0)
        Standard\puts(again)
        Standard\free(again)
        document\markup\ezxml_free(restored)
        Standard\free(encoded)
        document\markup\ezxml_free(root)
        return: 0
```

The restored id is 7 and the reserialized document exactly matches the expected XML. Free the buffer parsed in place only after destroying its tree.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_ezxml_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_ezxml_roundtrip.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d40db43917262b03"></a>
## `ezxml_attr`

returns the value of the requested tag attribute, or NULL if not found

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `attr` | `const_char_ptr` | Attribute name whose value is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * ezxml_attr ( ezxml_t xml , const char * attr )
```

**Native result:** `const char *`.

**Call shape [`ezxml_attr`](../document.lm2#L68232):**

```lm2
document\markup\ezxml\ezxml_attr(input_xml input_attr)
```

<details>
<summary>Details from the library documentation</summary>

returns the value of the requested tag attribute or NULL if not found

</details>

**C implementation:** [ezxml.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-76)

Source: [ezxml.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L75) · [ezxml.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L93) · [ezxml.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L94)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_992928b90745f64e"></a>
## `ezxml_child`

returns the first child tag (one level deeper) with the given name or NULL if not found

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `name` | `const_char_ptr` | Element tag name to create or look up. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_child ( ezxml_t xml , const char * name )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_child`](../document.lm2#L68244):**

```lm2
document\markup\ezxml\ezxml_child(input_xml input_name)
```

<a id="worked-capi_992928b90745f64e"></a>
**LMX example · `ezxml_child`**

Collect the inputs of `ezxml_child` in one method description.

```lm2
ReadEzxmlChild:
    document\markup\ezxml\ezxml_t: xml
    const_char_ptr: name
    return: document\markup\ezxml\ezxml_t
    run:
        return: document\markup\ezxml\ezxml_child(xml name)
```

Calling `run` yields a `ezxml_t` value that another method of the same input type can receive.

**C implementation:** [ezxml.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-60)

Source: [ezxml.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L75) · [ezxml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L77)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_23e3cb58bf89e52b"></a>
## `ezxml_cut`

removes a tag along with its subtags without freeing its memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_cut ( ezxml_t xml )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_cut`](../document.lm2#L68178):**

```lm2
document\markup\ezxml\ezxml_cut(input_xml)
```

<a id="worked-capi_23e3cb58bf89e52b"></a>
**LMX example · `ezxml_cut`**

Collect the inputs of `ezxml_cut` in one method description.

```lm2
ReadEzxmlCut:
    document\markup\ezxml\ezxml_t: xml
    return: document\markup\ezxml\ezxml_t
    run:
        return: document\markup\ezxml\ezxml_cut(xml)
```

Calling `run` yields a `ezxml_t` value that another method of the same input type can receive.

**C implementation:** [ezxml.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-966)

Source: [ezxml.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L965) · [ezxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L150) · [ezxml.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L151)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_faee904cba24c597"></a>
## `ezxml_error`

returns parser error message or empty string if none

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |

**LMX result type:** `const_char_ptr`.

```c
const char * ezxml_error ( ezxml_t xml )
```

**Native result:** `const char *`.

**Call shape [`ezxml_error`](../document.lm2#L68188):**

```lm2
document\markup\ezxml\ezxml_error(input_xml)
```

<details>
<summary>Details from the library documentation</summary>

return parser error message or empty string if none

</details>

**C implementation:** [ezxml.c:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-827)

Source: [ezxml.c:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L826) · [ezxml.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L115) · [ezxml.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L116)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_29727c81456c35c2"></a>
## `ezxml_free`

frees the memory allocated for an ezxml structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |

```c
void ezxml_free ( ezxml_t xml )
```

**Native result:** `void`.

**Call shape [`ezxml_free`](../document.lm2#L68207):**

```lm2
document\markup\ezxml\ezxml_free(input_xml)
```

<details>
<summary>Details from the library documentation</summary>

free the memory allocated for the ezxml structure

</details>

**C implementation:** [ezxml.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-784)

Source: [ezxml.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L783) · [ezxml.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L112) · [ezxml.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L113)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_e15635c914c8e95e"></a>
## `ezxml_get`

Traverses the ezxml sturcture to retrieve a specific subtag. Takes a variable length list of tag names and indexes. The argument list must be terminated by either an index of -1 or an empty string tag name. Example: title = ezxml_get(library, "shelf", 0, "book", 2, "title", -1); This retrieves the title of the 3rd book on the 1st shelf of library. Returns NULL if not found.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_get ( ezxml_t xml , ... )
```

**Native result:** `ezxml_t`.

**Call form `ezxml_get`:** variadic arguments require a finite typed specialization

**C implementation:** [ezxml.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-111)

Source: [ezxml.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L96) · [ezxml.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L102)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_e808c9fb7010b0a3"></a>
## `ezxml_idx`

Returns the Nth tag with the same name in the same section at the same depth or NULL if not found. An index of 0 returns the tag given.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `idx` | `int` | Zero-based occurrence index among sibling elements with the same name. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_idx ( ezxml_t xml , int idx )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_idx`](../document.lm2#L68329):**

```lm2
document\markup\ezxml\ezxml_idx(input_xml input_idx)
```

<details>
<summary>Details from the library documentation</summary>

returns the Nth tag with the same name in the same subsection or NULL if not
found

</details>

**C implementation:** [ezxml.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-69)

Source: [ezxml.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L67) · [ezxml.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L83) · [ezxml.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L85)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_6f2046823b043242"></a>
## `ezxml_insert`

inserts an existing tag into an ezxml structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `dest` | `ezxml_t` | Parent node under which the existing XML node is inserted. † |
| `off` | `size_t` | Byte offset within the parent's text at which the child element is inserted. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_insert ( ezxml_t xml , ezxml_t dest , size_t off )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_insert`](../document.lm2#L68315):**

```lm2
document\markup\ezxml\ezxml_insert(input_xml input_dest input_off)
```

**C implementation:** [ezxml.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-849)

Source: [ezxml.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L848) · [ezxml.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L153) · [ezxml.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L154)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_9bc2d779acaa09fb"></a>
## `ezxml_new`

returns a new empty ezxml structure with the given root tag name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | Element tag name to create or look up. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_new ( const char * name )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_new`](../document.lm2#L68157):**

```lm2
document\markup\ezxml\ezxml_new(input_name)
```

**C implementation:** [ezxml.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-834)

Source: [ezxml.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L833) · [ezxml.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L118) · [ezxml.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L119)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_e05c0ef009c8dde9"></a>
## `ezxml_parse_fd`

A wrapper for ezxml_parse_str() that accepts a file descriptor. First attempts to mem map the file. Failing that, reads the file into memory. Returns NULL on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | Open native file descriptor containing the XML input. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_parse_fd ( int fd )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_parse_fd`](../document.lm2#L68219):**

```lm2
document\markup\ezxml\ezxml_parse_fd(input_fd)
```

**C implementation:** [ezxml.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-626)

Source: [ezxml.c:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L623) · [ezxml.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L62) · [ezxml.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L65)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_465a455d60beba97"></a>
## `ezxml_parse_file`

a wrapper for ezxml_parse_fd() that accepts a file name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `const_char_ptr` | Filesystem path of the XML document to read. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_parse_file ( const char * file )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_parse_file`](../document.lm2#L68147):**

```lm2
document\markup\ezxml\ezxml_parse_file(input_file)
```

<a id="worked-capi_465a455d60beba97"></a>
**LMX example · `ezxml_parse_file`**

Collect the inputs of `ezxml_parse_file` in one method description.

```lm2
ReadEzxmlParseFile:
    const_char_ptr: file
    return: document\markup\ezxml\ezxml_t
    run:
        return: document\markup\ezxml\ezxml_parse_file(file)
```

Calling `run` yields a `ezxml_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

a wrapper for ezxml_parse_fd that accepts a file name

</details>

**C implementation:** [ezxml.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-656)

Source: [ezxml.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L655) · [ezxml.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L67) · [ezxml.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L68)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_1db9d26b8a0fa878"></a>
## `ezxml_parse_fp`

Wrapper for ezxml_parse_str() that accepts a file stream. Reads the entire stream into memory and then parses it. For xml files, use ezxml_parse_file() or ezxml_parse_fd()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_parse_fp ( FILE * fp )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_parse_fp`](../document.lm2#L68369):**

```lm2
document\markup\ezxml\ezxml_parse_fp(input_fp)
```

**C implementation:** [ezxml.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-605)

Source: [ezxml.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L602) · [ezxml.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L70) · [ezxml.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L73)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_fda3a8e750816438"></a>
## `ezxml_parse_str`

Given a string of xml data and its length, parses it and creates an ezxml structure. For efficiency, modifies the data by adding null terminators and decoding ampersand sequences. If you don't want this, copy the data and pass in the copy. Returns NULL on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | Mutable XML input buffer used by the parser and resulting node strings. † |
| `len` | `size_t` | Number of XML input bytes in the supplied buffer. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_parse_str ( char * s , size_t len )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_parse_str`](../document.lm2#L68357):**

```lm2
document\markup\ezxml\ezxml_parse_str(input_s input_len)
```

<details>
<summary>Details from the library documentation</summary>

parse the given xml string and return an ezxml structure

</details>

**C implementation:** [ezxml.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-470)

Source: [ezxml.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L469) · [ezxml.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L56) · [ezxml.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L60)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_98090be0e798bf9f"></a>
## `ezxml_pi`

returns a NULL terminated array of processing instructions for the given target

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `target` | `const_char_ptr` | Processing-instruction target name whose instructions are requested. † |

**LMX result type:** `const_char_ptr_ptr`.

```c
const char * * ezxml_pi ( ezxml_t xml , const char * target )
```

**Native result:** `const char * *`.

**Call shape [`ezxml_pi`](../document.lm2#L68256):**

```lm2
document\markup\ezxml\ezxml_pi(input_xml input_target)
```

<details>
<summary>Details from the library documentation</summary>

returns a null terminated array of processing instructions for the given
target

</details>

**C implementation:** [ezxml.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-124)

Source: [ezxml.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L122) · [ezxml.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L108) · [ezxml.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L110)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_de5b4a1fa60dd301"></a>
## `ezxml_set_attr`

Sets the given tag attribute or adds a new attribute if not found. A value of NULL will remove the specified attribute. Returns the tag given.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `name` | `const_char_ptr` | Name of the attribute to set or remove. † |
| `value` | `const_char_ptr` | Attribute text value, or null to remove the attribute. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_set_attr ( ezxml_t xml , const char * name , const char * value )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_set_attr`](../document.lm2#L68284):**

```lm2
document\markup\ezxml\ezxml_set_attr(input_xml input_name input_value)
```

**C implementation:** [ezxml.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-918)

Source: [ezxml.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L916) · [ezxml.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L139) · [ezxml.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L141)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_bbe2b58e6c125af7"></a>
## `ezxml_set_flag`

sets a flag for the given tag and returns the tag

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `flag` | `short` | Node bookkeeping flags controlling ownership of name and text storage. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_set_flag ( ezxml_t xml , short flag )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_set_flag`](../document.lm2#L68342):**

```lm2
document\markup\ezxml\ezxml_set_flag(input_xml input_flag)
```

**C implementation:** [ezxml.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-959)

Source: [ezxml.c:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L958) · [ezxml.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L147) · [ezxml.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L148)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_d1e703225cac16c7"></a>
## `ezxml_set_txt`

sets the character content for the given tag and returns the tag

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |
| `txt` | `const_char_ptr` | Character content assigned to the element. † |

**LMX result type:** `ezxml_t`.

```c
ezxml_t ezxml_set_txt ( ezxml_t xml , const char * txt )
```

**Native result:** `ezxml_t`.

**Call shape [`ezxml_set_txt`](../document.lm2#L68268):**

```lm2
document\markup\ezxml\ezxml_set_txt(input_xml input_txt)
```

**C implementation:** [ezxml.c:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-907)

Source: [ezxml.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L906) · [ezxml.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L132) · [ezxml.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L133)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)


<a id="method-capi_3f78ca0b18a71760"></a>
## `ezxml_toxml`

Converts an ezxml structure back to xml. Returns a string of xml data that must be freed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xml` | `ezxml_t` | XML node retaining its tag, attributes, text and parent/child/sibling relationships. † |

**LMX result type:** `@char`.

```c
char * ezxml_toxml ( ezxml_t xml )
```

**Native result:** `char *`.

**Call shape [`ezxml_toxml`](../document.lm2#L68198):**

```lm2
document\markup\ezxml\ezxml_toxml(input_xml)
```

**C implementation:** [ezxml.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fezxml%2Fezxml.c&lang=en#line-745)

Source: [ezxml.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.c#L743) · [ezxml.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L104) · [ezxml.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L106)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Author's source: ezxml](https://sourceforge.net/projects/ezxml/files/)
