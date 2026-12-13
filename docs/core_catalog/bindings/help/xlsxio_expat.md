# xlsxio:expat — method reference

Pinned source version: `2.11.0`. License: MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

<a id="example"></a>
## LMX example · `XML_GetCurrentLineNumber64`

Parse XML with `<root>`, `<item/>` and `</root>` on three lines and no trailing newline. Query Expat’s position at the end.

```lm2
XmlLine:
    document\markup\expat\XML_Parser: parser
    return: uint64_t
    run:
        return: document\markup\expat\XML_GetCurrentLineNumber64(parser)
```

Line numbering starts at one. The current line after the closing tag is 3.

[`XML_GetCurrentLineNumber64`](#method-capi_34b7ef32abb4b031)

## Practical examples

- [Read XML through Expat events](#scenario-more_data_expat_events)

## Function examples

[`XML_GetCurrentByteCount64`](#worked-capi_fa19884b4c447a37) · [`XML_GetSpecifiedAttributeCount`](#worked-capi_7ecae66ef4559ba7) · [`XML_SetHashSalt16Bytes`](#worked-capi_b6cc821d0286eb16)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_5e236de9a4cbdf48"></a>
## `XML_DefaultCurrent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

```c
XMLPARSEAPI ( void ) XML_DefaultCurrent ( XML_Parser parser )
```

**Native result:** `void`.

**Call shape [`XML_DefaultCurrent`](../document.lm2#L67842):**

```lm2
document\markup\expat\XML_DefaultCurrent(input_parser)
```

**C implementation:** [xmlparse.c:3119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3119)

Source: [expat.h:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-685) · [LMX adapter: document.lm2:67838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67838)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_47aa5b7890ac2eb4"></a>
## `XML_ErrorString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `enum_XML_Error` | Expat parse-error code whose explanatory text is requested. † |

**LMX result type:** `const: @XML_LChar`.

```c
XMLPARSEAPI ( const XML_LChar * ) XML_ErrorString ( enum XML_Error code )
```

**Native result:** `const XML_LChar *`.

**Upstream usage excerpt:**

```c
  done = feof(stdin) ? XML_TRUE : XML_FALSE;

  if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
    fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
            XML_GetCurrentLineNumber64(parser),
            XML_ErrorString(XML_GetErrorCode(parser)));
    XML_ParserFree(parser);
    return 1;
  }
} while (! done);

XML_ParserFree(parser);
return 0;
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_ErrorString`](../document.lm2#L67994):**

```lm2
document\markup\expat\XML_ErrorString(input_code)
```

**C implementation:** [xmlparse.c:3134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3134)

Source: [expat.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1035) · [LMX adapter: document.lm2:67989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67989) · [elements.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-110)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_580f9c57f65d092f"></a>
## `XML_ExpatVersion`

### Arguments

No arguments.

**LMX result type:** `const: @XML_LChar`.

```c
XMLPARSEAPI ( const XML_LChar * ) XML_ExpatVersion ( void )
```

**Native result:** `const XML_LChar *`.

**Call shape [`XML_ExpatVersion`](../document.lm2#L68796):**

```lm2
document\markup\expat\XML_ExpatVersion()
```

**C implementation:** [xmlparse.c:3242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3242)

Source: [expat.h:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1039) · [LMX adapter: document.lm2:68791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68791)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_0206c199f66d1c0f"></a>
## `XML_ExpatVersionInfo`

### Arguments

No arguments.

**LMX result type:** `XML_Expat_Version`.

```c
XMLPARSEAPI ( XML_Expat_Version ) XML_ExpatVersionInfo ( void )
```

**Native result:** `XML_Expat_Version`.

**Call shape [`XML_ExpatVersionInfo`](../document.lm2#L68780):**

```lm2
document\markup\expat\XML_ExpatVersionInfo()
```

**C implementation:** [xmlparse.c:3261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3261)

Source: [expat.h:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1051) · [LMX adapter: document.lm2:68775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68775)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_c0746902cd2ae0dd"></a>
## `XML_ExternalEntityParserCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `context` | `const: @XML_Char` | Entity-reference context supplied by the external-entity callback, including namespace and open-entity information. † |
| `encoding` | `const: @XML_Char` | Explicit input character-encoding name, or null to use XML encoding detection where permitted. † |

**LMX result type:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ExternalEntityParserCreate ( XML_Parser parser , const XML_Char * context , const XML_Char * encoding )
```

**Native result:** `XML_Parser`.

**Call shape [`XML_ExternalEntityParserCreate`](../document.lm2#L68681):**

```lm2
document\markup\expat\XML_ExternalEntityParserCreate(input_parser input_context input_encoding)
```

**C implementation:** [xmlparse.c:1719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1719)

Source: [expat.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-887) · [LMX adapter: document.lm2:68671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68671)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_87474315b2bf15c3"></a>
## `XML_FreeContentModel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `model` | `@XML_Content` | Element-content model allocated for an element-declaration callback to release. † |

```c
XMLPARSEAPI ( void ) XML_FreeContentModel ( XML_Parser parser , XML_Content * model )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
static void XMLCALL
handleElementDeclaration(void *userData, const XML_Char *name,
                         XML_Content *model) {
  XML_Parser parser = userData;
  const bool success = dumpContentModel(name, model);
  XML_FreeContentModel(parser, model);
  if (! success) {
    XML_StopParser(parser, /* resumable= */ XML_FALSE);
  }
}

int
main(void) {
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_FreeContentModel`](../document.lm2#L68619):**

```lm2
document\markup\expat\XML_FreeContentModel(input_parser input_model)
```

**C implementation:** [xmlparse.c:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3078)

Source: [expat.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1014) · [LMX adapter: document.lm2:68613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68613) · [element_declarations.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=en#line-183)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_373d980f444c88ae"></a>
## `XML_GetBase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `const: @XML_Char`.

```c
XMLPARSEAPI ( const XML_Char * ) XML_GetBase ( XML_Parser parser )
```

**Native result:** `const XML_Char *`.

**Call shape [`XML_GetBase`](../document.lm2#L67815):**

```lm2
document\markup\expat\XML_GetBase(input_parser)
```

**C implementation:** [xmlparse.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2040)

Source: [expat.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-761) · [LMX adapter: document.lm2:67810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67810)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_bb3ecd4e78be4eec"></a>
## `XML_GetBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `len` | `int` | Minimum writable byte capacity requested for the next input chunk. † |

**LMX result type:** `@`.

```c
XMLPARSEAPI ( void * ) XML_GetBuffer ( XML_Parser parser , int len )
```

**Native result:** `void *`.

**Upstream usage excerpt:**

```c

XML_SetUserData(parser, &depth);
XML_SetElementHandler(parser, startElement, endElement);

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
    return 1;
  }

  const size_t len = fread(buf, 1, BUFFER_SIZE, stdin);
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_GetBuffer`](../document.lm2#L68564):**

```lm2
document\markup\expat\XML_GetBuffer(input_parser input_len)
```

**C implementation:** [xmlparse.c:2725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2725)

Source: [expat.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-793) · [LMX adapter: document.lm2:68557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68557) · [elements.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-90)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_98c2d91e795620fc"></a>
## `XML_GetBuffer64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `len` | `size_t` | Minimum writable byte capacity requested for the next input chunk. † |

**LMX result type:** `@`.

```c
XMLPARSEAPI ( void * ) XML_GetBuffer64 ( XML_Parser parser , size_t len )
```

**Native result:** `void *`.

**Call shape [`XML_GetBuffer64`](../document.lm2#L68707):**

```lm2
document\markup\expat\XML_GetBuffer64(input_parser input_len)
```

**C implementation:** [xmlparse.c:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2738)

Source: [expat.h:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-797) · [LMX adapter: document.lm2:68700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68700)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_3c8b73831a16ce0a"></a>
## `XML_GetCurrentByteCount`

DEPRECATED since Expat 2.9.0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) XMLPARSEAPI ( int ) XML_GetCurrentByteCount ( XML_Parser parser )
```

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) int`.

**Call form `XML_GetCurrentByteCount`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [xmlparse.c:2971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2971)

Source: [xmlparse.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2969) · [expat.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-987) · [LMX description: xlsxio_expat.lmx:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-76)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_fa19884b4c447a37"></a>
## `XML_GetCurrentByteCount64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `uint64_t`.

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentByteCount64 ( XML_Parser parser )
```

**Native result:** `uint64_t`.

**Call shape [`XML_GetCurrentByteCount64`](../document.lm2#L67824):**

```lm2
document\markup\expat\XML_GetCurrentByteCount64(input_parser)
```

<a id="worked-capi_fa19884b4c447a37"></a>
**LMX example · `XML_GetCurrentByteCount64`**

Compare the result of `XML_GetCurrentByteCount64` with a threshold of 16, including the boundary.

```lm2
uint64_t: measured := document\markup\expat\XML_GetCurrentByteCount64(parser)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [xmlparse.c:2960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2960)

Source: [expat.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-989) · [LMX adapter: document.lm2:67819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67819)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_2e5126f02e2cb4ea"></a>
## `XML_GetCurrentByteIndex`

DEPRECATED since Expat 2.9.0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XMLPARSEAPI ( XML_Index ) XML_GetCurrentByteIndex ( XML_Parser parser )
```

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XML_Index`.

**Call form `XML_GetCurrentByteIndex`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [xmlparse.c:2950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2950)

Source: [xmlparse.c:2948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2948) · [expat.h:979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-979) · [LMX description: xlsxio_expat.lmx:78](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-78)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dd08d162f8255bfd"></a>
## `XML_GetCurrentByteIndex64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `int64_t`.

```c
XMLPARSEAPI ( int64_t ) XML_GetCurrentByteIndex64 ( XML_Parser parser )
```

**Native result:** `int64_t`.

**Call shape [`XML_GetCurrentByteIndex64`](../document.lm2#L67806):**

```lm2
document\markup\expat\XML_GetCurrentByteIndex64(input_parser)
```

**C implementation:** [xmlparse.c:2938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2938)

Source: [expat.h:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-980) · [LMX adapter: document.lm2:67801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67801)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_8f61b7318e3fdeca"></a>
## `XML_GetCurrentColumnNumber`

DEPRECATED since Expat 2.9.0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentColumnNumber ( XML_Parser parser )
```

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XML_Size`.

**Call form `XML_GetCurrentColumnNumber`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [xmlparse.c:3068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3068)

Source: [xmlparse.c:3066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3066) · [expat.h:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-976) · [LMX description: xlsxio_expat.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-80)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_c03f745c58a8484e"></a>
## `XML_GetCurrentColumnNumber64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `uint64_t`.

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentColumnNumber64 ( XML_Parser parser )
```

**Native result:** `uint64_t`.

**Call shape [`XML_GetCurrentColumnNumber64`](../document.lm2#L67829):**

```lm2
document\markup\expat\XML_GetCurrentColumnNumber64(input_parser)
```

**C implementation:** [xmlparse.c:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3055)

Source: [expat.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-977) · [LMX adapter: document.lm2:67819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67819)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1ad544854b5b006b"></a>
## `XML_GetCurrentLineNumber`

DEPRECATED since Expat 2.9.0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentLineNumber ( XML_Parser parser )
```

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XML_Size`.

**Call form `XML_GetCurrentLineNumber`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [xmlparse.c:3045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3045)

Source: [xmlparse.c:3043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3043) · [expat.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-973) · [LMX description: xlsxio_expat.lmx:82](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-82)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_34b7ef32abb4b031"></a>
## `XML_GetCurrentLineNumber64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `uint64_t`.

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentLineNumber64 ( XML_Parser parser )
```

**Native result:** `uint64_t`.

**Upstream usage excerpt:**

```c

  done = feof(stdin) ? XML_TRUE : XML_FALSE;

  if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
    fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
            XML_GetCurrentLineNumber64(parser),
            XML_ErrorString(XML_GetErrorCode(parser)));
    XML_ParserFree(parser);
    return 1;
  }
} while (! done);

XML_ParserFree(parser);
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_GetCurrentLineNumber64`](../document.lm2#L67834):**

```lm2
document\markup\expat\XML_GetCurrentLineNumber64(input_parser)
```

**C implementation:** [xmlparse.c:3032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3032)

Source: [expat.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-974) · [LMX adapter: document.lm2:67819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67819) · [elements.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-109)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_73a8f7b613882994"></a>
## `XML_GetErrorCode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `enum_XML_Error`.

```c
XMLPARSEAPI ( enum XML_Error ) XML_GetErrorCode ( XML_Parser parser )
```

**Native result:** `enum XML_Error`.

**Upstream usage excerpt:**

```c
  done = feof(stdin) ? XML_TRUE : XML_FALSE;

  if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
    fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
            XML_GetCurrentLineNumber64(parser),
            XML_ErrorString(XML_GetErrorCode(parser)));
    XML_ParserFree(parser);
    return 1;
  }
} while (! done);

XML_ParserFree(parser);
return 0;
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_GetErrorCode`](../document.lm2#L67774):**

```lm2
document\markup\expat\XML_GetErrorCode(input_parser)
```

**C implementation:** [xmlparse.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2931)

Source: [expat.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-950) · [LMX adapter: document.lm2:67769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67769) · [elements.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-110)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_11b025eec4a97283"></a>
## `XML_GetFeatureList`

### Arguments

No arguments.

**LMX result type:** `const: @XML_Feature`.

```c
XMLPARSEAPI ( const XML_Feature * ) XML_GetFeatureList ( void )
```

**Native result:** `const XML_Feature *`.

**Call shape [`XML_GetFeatureList`](../document.lm2#L68788):**

```lm2
document\markup\expat\XML_GetFeatureList()
```

**C implementation:** [xmlparse.c:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3272)

Source: [expat.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1088) · [LMX adapter: document.lm2:68783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68783)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_85a480f05b1d394b"></a>
## `XML_GetIdAttributeIndex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `int`.

```c
XMLPARSEAPI ( int ) XML_GetIdAttributeIndex ( XML_Parser parser )
```

**Native result:** `int`.

**Call shape [`XML_GetIdAttributeIndex`](../document.lm2#L67792):**

```lm2
document\markup\expat\XML_GetIdAttributeIndex(input_parser)
```

**C implementation:** [xmlparse.c:2054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2054)

Source: [expat.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-779) · [LMX adapter: document.lm2:67787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67787)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_bac70aff323f748c"></a>
## `XML_GetInputContext`

DEPRECATED since Expat 2.9.0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `offset` | `@int` | Receives the current parse position as a byte offset inside the returned context buffer. † |
| `size` | `@int` | Receives the total byte length of the available input-context buffer. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) XMLPARSEAPI ( const char * ) XML_GetInputContext ( XML_Parser parser , int * offset , int * size )
```

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) const char *`.

**Call form `XML_GetInputContext`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [xmlparse.c:3000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3000)

Source: [xmlparse.c:2998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2998) · [expat.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1003) · [LMX description: xlsxio_expat.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-90)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dd8288bf54fed455"></a>
## `XML_GetInputContext64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `offset` | `@int64_t` | Receives the current parse position as a byte offset inside the returned context buffer. † |
| `size` | `@uint64_t` | Receives the total byte length of the available input-context buffer. † |

**LMX result type:** `const: @char`.

```c
XMLPARSEAPI ( const char * ) XML_GetInputContext64 ( XML_Parser parser , int64_t * offset , uint64_t * size )
```

**Native result:** `const char *`.

**Call shape [`XML_GetInputContext64`](../document.lm2#L68695):**

```lm2
document\markup\expat\XML_GetInputContext64(input_parser input_offset input_size)
```

**C implementation:** [xmlparse.c:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2979)

Source: [expat.h:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1005) · [LMX adapter: document.lm2:68686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68686)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e4b7490eea144f01"></a>
## `XML_GetParsingStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `status` | `@XML_ParsingStatus` | Receives the parser's active, suspended or finished state and final-buffer flag. † |

```c
XMLPARSEAPI ( void ) XML_GetParsingStatus ( XML_Parser parser , XML_ParsingStatus * status )
```

**Native result:** `void`.

**Call shape [`XML_GetParsingStatus`](../document.lm2#L68630):**

```lm2
document\markup\expat\XML_GetParsingStatus(input_parser input_status)
```

**C implementation:** [xmlparse.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2923)

Source: [expat.h:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-868) · [LMX adapter: document.lm2:68624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68624)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_714bed509313ae45"></a>
## `XML_GetPropertyBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `property` | `enum_XML_Parser_Property` | Parser-property identifier whose value type must match this accessor. † |
| `value` | `@XML_Bool` | Receives the current value of the selected parser property. † |

**LMX result type:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyBool ( XML_Parser parser , enum XML_Parser_Property property , XML_Bool * value )
```

**Native result:** `enum XML_Prop_Error`.

**Call shape [`XML_GetPropertyBool`](../document.lm2#L68481):**

```lm2
document\markup\expat\XML_GetPropertyBool(input_parser input_property input_value)
```

**C implementation:** [xmlparse.c:3529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3529)

Source: [expat.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1107) · [LMX adapter: document.lm2:68472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68472)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_10a19c4c3251c35f"></a>
## `XML_GetPropertyDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `property` | `enum_XML_Parser_Property` | Parser-property identifier whose value type must match this accessor. † |
| `value` | `@double` | Receives the current value of the selected parser property. † |

**LMX result type:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyDouble ( XML_Parser parser , enum XML_Parser_Property property , double * value )
```

**Native result:** `enum XML_Prop_Error`.

**Call shape [`XML_GetPropertyDouble`](../document.lm2#L68495):**

```lm2
document\markup\expat\XML_GetPropertyDouble(input_parser input_property input_value)
```

**C implementation:** [xmlparse.c:3556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3556)

Source: [expat.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1110) · [LMX adapter: document.lm2:68486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68486)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_165a7bd9809470a1"></a>
## `XML_GetPropertyUInt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `property` | `enum_XML_Parser_Property` | Parser-property identifier whose value type must match this accessor. † |
| `value` | `@uint64_t` | Receives the current value of the selected parser property. † |

**LMX result type:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyUInt64 ( XML_Parser parser , enum XML_Parser_Property property , uint64_t * value )
```

**Native result:** `enum XML_Prop_Error`.

**Call shape [`XML_GetPropertyUInt64`](../document.lm2#L68509):**

```lm2
document\markup\expat\XML_GetPropertyUInt64(input_parser input_property input_value)
```

**C implementation:** [xmlparse.c:3585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3585)

Source: [expat.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1113) · [LMX adapter: document.lm2:68500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68500)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_7ecae66ef4559ba7"></a>
## `XML_GetSpecifiedAttributeCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `int`.

```c
XMLPARSEAPI ( int ) XML_GetSpecifiedAttributeCount ( XML_Parser parser )
```

**Native result:** `int`.

**Call shape [`XML_GetSpecifiedAttributeCount`](../document.lm2#L67797):**

```lm2
document\markup\expat\XML_GetSpecifiedAttributeCount(input_parser)
```

<a id="worked-capi_7ecae66ef4559ba7"></a>
**LMX example · `XML_GetSpecifiedAttributeCount`**

Compare the result of `XML_GetSpecifiedAttributeCount` with a threshold of 16, including the boundary.

```lm2
int:
    measured := document\markup\expat\XML_GetSpecifiedAttributeCount(parser)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [xmlparse.c:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2047)

Source: [expat.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-770) · [LMX adapter: document.lm2:67787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67787)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_7704fc04908fea29"></a>
## `XML_MemFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `ptr` | `@` | Existing allocation managed by this parser's memory functions. † |

```c
XMLPARSEAPI ( void ) XML_MemFree ( XML_Parser parser , void * ptr )
```

**Native result:** `void`.

**Call shape [`XML_MemFree`](../document.lm2#L68598):**

```lm2
document\markup\expat\XML_MemFree(input_parser input_ptr)
```

**C implementation:** [xmlparse.c:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3108)

Source: [expat.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1027) · [LMX adapter: document.lm2:68592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68592)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_d7a9b4b51bc49ae8"></a>
## `XML_MemMalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

```c
XMLPARSEAPI ( void * ) XML_ATTR_MALLOC XML_ATTR_ALLOC_SIZE ( 2 ) XML_MemMalloc ( XML_Parser parser , size_t size )
```

**Native result:** `void * XML_ATTR_MALLOC XML_ATTR_ALLOC_SIZE ( 2 )`.

**Call form `XML_MemMalloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [xmlparse.c:3088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3088)

Source: [expat.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1020) · [LMX description: xlsxio_expat.lmx:99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-99)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_7bd378b9cde779d8"></a>
## `XML_MemRealloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `ptr` | `@` | Existing allocation managed by this parser's memory functions. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

```c
XMLPARSEAPI ( void * ) XML_ATTR_ALLOC_SIZE ( 3 ) XML_MemRealloc ( XML_Parser parser , void * ptr , size_t size )
```

**Native result:** `void * XML_ATTR_ALLOC_SIZE ( 3 )`.

**Call form `XML_MemRealloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [xmlparse.c:3098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3098)

Source: [expat.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1024) · [LMX description: xlsxio_expat.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-100)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_05824a9ffe42e3ee"></a>
## `XML_Parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `s` | `const: @char` | Next encoded XML input chunk to feed to the parser. † |
| `len` | `int` | Number of bytes supplied in the current input chunk. † |
| `isFinal` | `int` | Nonzero marks this chunk as the final input, requiring a complete XML document. † |

**LMX result type:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_Parse ( XML_Parser parser , const char * s , int len , int isFinal )
```

**Native result:** `enum XML_Status`.

**Call shape [`XML_Parse`](../document.lm2#L68398):**

```lm2
document\markup\expat\XML_Parse(input_parser input_s input_len input_isFinal)
```

**C implementation:** [xmlparse.c:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2346)

Source: [expat.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-786) · [LMX adapter: document.lm2:68388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68388)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)

<a id="scenario-more_data_expat_events"></a>
**Read XML through Expat events**

Feed an XML document in two chunks. Callbacks count open elements and collect text while preserving their state between XML_Parse calls.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/xlsxio_expat.lm2"

ExpatEvents:
    return: int
    run:
        document\markup\expat\XML_Parser: parser := document\markup\XML_ParserCreate(0)
        ExpatNative\Events: events
        Standard\memset(@events, 0, sizeof(events))
        Standard\assert(parser != 0)
        document\markup\XML_SetUserData(parser, @events)
        document\markup\XML_SetElementHandler(parser, ExpatNative\startCallback(), ExpatNative\endCallback())
        document\markup\XML_SetCharacterDataHandler(parser, ExpatNative\textCallback())
        Standard\assert(document\markup\XML_Parse(parser, "<root><value>4", 14, ExpatNative\XML_FALSE()) = ExpatNative\XML_STATUS_OK())
        Standard\assert(document\markup\XML_Parse(parser, "2</value></root>", 16, ExpatNative\XML_TRUE()) = ExpatNative\XML_STATUS_OK())
        Standard\assert(events\starts = 2 && events\depth = 0 && Standard\strcmp(@events\text[0], "42") = 0)
        document\markup\XML_ParserFree(parser)
        Standard\puts("Expat: 2 elements, text 42")
        return: 0
```

After the final chunk, two elements have been read, depth returns to zero and text equals 42. The final-chunk flag makes the parser verify that the XML is complete.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_expat_events.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_expat_events.lm3&lang=en&ref=main#line-1)


<a id="method-capi_5e8706ef1c7c4a01"></a>
## `XML_Parse64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `s` | `const: @char` | Next encoded XML input chunk to feed to the parser. † |
| `len` | `size_t` | Number of bytes supplied in the current input chunk. † |
| `isFinal` | `XML_Bool` | Nonzero marks this chunk as the final input, requiring a complete XML document. † |

**LMX result type:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_Parse64 ( XML_Parser parser , const char * s , size_t len , XML_Bool isFinal )
```

**Native result:** `enum XML_Status`.

**Call shape [`XML_Parse64`](../document.lm2#L68414):**

```lm2
document\markup\expat\XML_Parse64(input_parser input_s input_len input_isFinal)
```

**C implementation:** [xmlparse.c:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2357)

Source: [expat.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-790) · [LMX adapter: document.lm2:68403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68403)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_0b4f821583baddb2"></a>
## `XML_ParseBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `len` | `int` | Number of bytes supplied in the current input chunk. † |
| `isFinal` | `int` | Nonzero marks this chunk as the final input, requiring a complete XML document. † |

**LMX result type:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_ParseBuffer ( XML_Parser parser , int len , int isFinal )
```

**Native result:** `enum XML_Status`.

**Call shape [`XML_ParseBuffer`](../document.lm2#L68577):**

```lm2
document\markup\expat\XML_ParseBuffer(input_parser input_len input_isFinal)
```

**C implementation:** [xmlparse.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2606)

Source: [expat.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-800) · [LMX adapter: document.lm2:68569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68569)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_49d7a904d935c5d9"></a>
## `XML_ParseBuffer64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `len` | `size_t` | Number of bytes supplied in the current input chunk. † |
| `isFinal` | `XML_Bool` | Nonzero marks this chunk as the final input, requiring a complete XML document. † |

**LMX result type:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_ParseBuffer64 ( XML_Parser parser , size_t len , XML_Bool isFinal )
```

**Native result:** `enum XML_Status`.

**Upstream usage excerpt:**

```c
    return 1;
  }

  done = feof(stdin) ? XML_TRUE : XML_FALSE;

  if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
    fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
            XML_GetCurrentLineNumber64(parser),
            XML_ErrorString(XML_GetErrorCode(parser)));
    XML_ParserFree(parser);
    return 1;
  }
} while (! done);
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_ParseBuffer64`](../document.lm2#L68721):**

```lm2
document\markup\expat\XML_ParseBuffer64(input_parser input_len input_isFinal)
```

**C implementation:** [xmlparse.c:2619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2619)

Source: [expat.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-804) · [LMX adapter: document.lm2:68712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68712) · [elements.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-107)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_4ee9f74c4d42665e"></a>
## `XML_ParserCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoding` | `const: @XML_Char` | Explicit input character-encoding name, or null to use XML encoding detection where permitted. † |

**LMX result type:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreate ( const XML_Char * encoding )
```

**Native result:** `XML_Parser`.

**Upstream usage excerpt:**

```c
  *depthPtr -= 1;
}

int
main(void) {
  XML_Parser parser = XML_ParserCreate(NULL);
  XML_Bool done;
  size_t depth = 0;

  if (! parser) {
    fprintf(stderr, "Couldn't allocate memory for parser\n");
    return 1;
  }
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_ParserCreate`](../document.lm2#L68807):**

```lm2
document\markup\expat\XML_ParserCreate(input_encoding)
```

**C implementation:** [xmlparse.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1083)

Source: [expat.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-262) · [LMX adapter: document.lm2:68801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68801) · [elements.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-77)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_86661bd30cfac284"></a>
## `XML_ParserCreateNS`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoding` | `const: @XML_Char` | Explicit input character-encoding name, or null to use XML encoding detection where permitted. † |
| `namespaceSeparator` | `XML_Char` | Character separating namespace URI from local name in expanded element and attribute names. † |

**LMX result type:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreateNS ( const XML_Char * encoding , XML_Char namespaceSeparator )
```

**Native result:** `XML_Parser`.

**Call shape [`XML_ParserCreateNS`](../document.lm2#L68755):**

```lm2
document\markup\expat\XML_ParserCreateNS(input_encoding input_namespaceSeparator)
```

**C implementation:** [xmlparse.c:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1088)

Source: [expat.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-287) · [LMX adapter: document.lm2:68746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68746)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_62bc54b9f78c93c4"></a>
## `XML_ParserCreate_MM`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoding` | `const: @XML_Char` | Explicit input character-encoding name, or null to use XML encoding detection where permitted. † |
| `memsuite` | `const: @XML_Memory_Handling_Suite` | Allocation, reallocation and free callbacks used by the parser. † |
| `namespaceSeparator` | `const: @XML_Char` | Optional pointer to the namespace separator character, or null to disable namespace expansion. † |

**LMX result type:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreate_MM ( const XML_Char * encoding , const XML_Memory_Handling_Suite * memsuite , const XML_Char * namespaceSeparator )
```

**Native result:** `XML_Parser`.

**Call shape [`XML_ParserCreate_MM`](../document.lm2#L68771):**

```lm2
document\markup\expat\XML_ParserCreate_MM(input_encoding input_memsuite input_namespaceSeparator)
```

**C implementation:** [xmlparse.c:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1313)

Source: [expat.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-299) · [LMX adapter: document.lm2:68760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68760)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_f0c0f3421de2450d"></a>
## `XML_ParserFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

```c
XMLPARSEAPI ( void ) XML_ParserFree ( XML_Parser parser )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
    return 1;
  }

  const size_t len = fread(buf, 1, BUFFER_SIZE, stdin);

  if (ferror(stdin)) {
    fprintf(stderr, "Read error\n");
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_ParserFree`](../document.lm2#L67847):**

```lm2
document\markup\expat\XML_ParserFree(input_parser)
```

**C implementation:** [xmlparse.c:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1904)

Source: [expat.h:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1031) · [LMX adapter: document.lm2:67838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67838) · [elements.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-93)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_4d8855cb3ef63ed4"></a>
## `XML_ParserReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `encoding` | `const: @XML_Char` | Explicit input character-encoding name, or null to use XML encoding detection where permitted. † |

**LMX result type:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_ParserReset ( XML_Parser parser , const XML_Char * encoding )
```

**Native result:** `XML_Bool`.

**Call shape [`XML_ParserReset`](../document.lm2#L68654):**

```lm2
document\markup\expat\XML_ParserReset(input_parser input_encoding)
```

**C implementation:** [xmlparse.c:1626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1626)

Source: [expat.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-313) · [LMX adapter: document.lm2:68646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68646)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_fb0a37ff6a66a134"></a>
## `XML_ResumeParser`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

**LMX result type:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_ResumeParser ( XML_Parser parser )
```

**Native result:** `enum XML_Status`.

**Call shape [`XML_ResumeParser`](../document.lm2#L67783):**

```lm2
document\markup\expat\XML_ResumeParser(input_parser)
```

**C implementation:** [xmlparse.c:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2881)

Source: [expat.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-853) · [LMX adapter: document.lm2:67778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67778)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_a767b61602670e98"></a>
## `XML_SetAllocTrackerActivationThreshold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `activationThresholdBytes` | `ulonglong` | Allocated-memory threshold in bytes after which memory-amplification checks activate. † |

**LMX result type:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetAllocTrackerActivationThreshold ( XML_Parser parser , unsigned long long activationThresholdBytes )
```

**Native result:** `XML_Bool`.

**Call shape [`XML_SetAllocTrackerActivationThreshold`](../document.lm2#L68734):**

```lm2
document\markup\expat\XML_SetAllocTrackerActivationThreshold(input_parser input_activationThresholdBytes)
```

**C implementation:** [xmlparse.c:3417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3417)

Source: [expat.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1145) · [LMX adapter: document.lm2:68726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68726)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_2592bf059f378030"></a>
## `XML_SetAllocTrackerMaximumAmplification`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `maximumAmplificationFactor` | `float` | Maximum permitted ratio used by the parser's allocation-amplification protection. † |

**LMX result type:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetAllocTrackerMaximumAmplification ( XML_Parser parser , float maximumAmplificationFactor )
```

**Native result:** `XML_Bool`.

**Call shape [`XML_SetAllocTrackerMaximumAmplification`](../document.lm2#L68536):**

```lm2
document\markup\expat\XML_SetAllocTrackerMaximumAmplification(input_parser input_maximumAmplificationFactor)
```

**C implementation:** [xmlparse.c:3393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3393)

Source: [expat.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1140) · [LMX adapter: document.lm2:68528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68528)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e8787e17092ed803"></a>
## `XML_SetAttlistDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `attdecl` | `XML_AttlistDeclHandler` | Callback for attribute-list declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetAttlistDeclHandler ( XML_Parser parser , XML_AttlistDeclHandler attdecl )
```

**Native result:** `void`.

**Call shape [`XML_SetAttlistDeclHandler`](../document.lm2#L68053):**

```lm2
document\markup\expat\XML_SetAttlistDeclHandler(input_parser input_attdecl)
```

**C implementation:** [xmlparse.c:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2247)

Source: [expat.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-234) · [LMX adapter: document.lm2:68047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68047)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_aaffce21d516dc3e"></a>
## `XML_SetBase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `base` | `const: @XML_Char` | Base URI used to resolve relative external-entity system identifiers. † |

**LMX result type:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_SetBase ( XML_Parser parser , const XML_Char * base )
```

**Native result:** `enum XML_Status`.

**Call shape [`XML_SetBase`](../document.lm2#L68642):**

```lm2
document\markup\expat\XML_SetBase(input_parser input_base)
```

**C implementation:** [xmlparse.c:2026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2026)

Source: [expat.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-758) · [LMX adapter: document.lm2:68635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68635)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_48901735b112caa2"></a>
## `XML_SetBillionLaughsAttackProtectionActivationThreshold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `activationThresholdBytes` | `ulonglong` | Processed-input byte threshold after which entity-expansion amplification checks activate. † |

**LMX result type:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetBillionLaughsAttackProtectionActivationThreshold ( XML_Parser parser , unsigned long long activationThresholdBytes )
```

**Native result:** `XML_Bool`.

**Call shape [`XML_SetBillionLaughsAttackProtectionActivationThreshold`](../document.lm2#L68741):**

```lm2
document\markup\expat\XML_SetBillionLaughsAttackProtectionActivationThreshold(input_parser input_activationThresholdBytes)
```

**C implementation:** [xmlparse.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3365)

Source: [expat.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1135) · [LMX adapter: document.lm2:68726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68726)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_40989275a185221d"></a>
## `XML_SetBillionLaughsAttackProtectionMaximumAmplification`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `maximumAmplificationFactor` | `float` | Maximum permitted amplification factor for entity-expanded input. † |

**LMX result type:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetBillionLaughsAttackProtectionMaximumAmplification ( XML_Parser parser , float maximumAmplificationFactor )
```

**Native result:** `XML_Bool`.

**Call shape [`XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../document.lm2#L68542):**

```lm2
document\markup\expat\XML_SetBillionLaughsAttackProtectionMaximumAmplification(input_parser input_maximumAmplificationFactor)
```

**C implementation:** [xmlparse.c:3341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3341)

Source: [expat.h:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1129) · [LMX adapter: document.lm2:68528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68528)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_728d60d2550eb950"></a>
## `XML_SetCdataSectionHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `start` | `XML_StartCdataSectionHandler` | Callback invoked at the start of CDATA sections. † |
| `end` | `XML_EndCdataSectionHandler` | Callback invoked at the end of CDATA sections. † |

```c
XMLPARSEAPI ( void ) XML_SetCdataSectionHandler ( XML_Parser parser , XML_StartCdataSectionHandler start , XML_EndCdataSectionHandler end )
```

**Native result:** `void`.

**Call shape [`XML_SetCdataSectionHandler`](../document.lm2#L68274):**

```lm2
document\markup\expat\XML_SetCdataSectionHandler(input_parser input_start input_end)
```

**C implementation:** [xmlparse.c:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2102)

Source: [expat.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-599) · [LMX adapter: document.lm2:68266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68266)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_c6799fae3f8c5fa1"></a>
## `XML_SetCharacterDataHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_CharacterDataHandler` | Callback for character-data fragments. † |

```c
XMLPARSEAPI ( void ) XML_SetCharacterDataHandler ( XML_Parser parser , XML_CharacterDataHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetCharacterDataHandler`](../document.lm2#L68100):**

```lm2
document\markup\expat\XML_SetCharacterDataHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2082)

Source: [expat.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-589) · [LMX adapter: document.lm2:68094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68094)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_be0afb9d2301c46f"></a>
## `XML_SetCommentHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_CommentHandler` | Callback for XML comments. † |

```c
XMLPARSEAPI ( void ) XML_SetCommentHandler ( XML_Parser parser , XML_CommentHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetCommentHandler`](../document.lm2#L68111):**

```lm2
document\markup\expat\XML_SetCommentHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2096)

Source: [expat.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-596) · [LMX adapter: document.lm2:68105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68105)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dd25818782d71bf5"></a>
## `XML_SetDefaultHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_DefaultHandler` | Callback for raw markup not handled by a more specific callback. † |

```c
XMLPARSEAPI ( void ) XML_SetDefaultHandler ( XML_Parser parser , XML_DefaultHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetDefaultHandler`](../document.lm2#L68122):**

```lm2
document\markup\expat\XML_SetDefaultHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2126)

Source: [expat.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-616) · [LMX adapter: document.lm2:68116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68116)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1336f1937a8971c3"></a>
## `XML_SetDefaultHandlerExpand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_DefaultHandler` | Callback for otherwise unhandled text with internal-entity expansion. † |

```c
XMLPARSEAPI ( void ) XML_SetDefaultHandlerExpand ( XML_Parser parser , XML_DefaultHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetDefaultHandlerExpand`](../document.lm2#L68128):**

```lm2
document\markup\expat\XML_SetDefaultHandlerExpand(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2134)

Source: [expat.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-623) · [LMX adapter: document.lm2:68116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68116)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_7ebb3ba4a5a246bc"></a>
## `XML_SetDoctypeDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `start` | `XML_StartDoctypeDeclHandler` | Callback invoked at the start of document-type declarations. † |
| `end` | `XML_EndDoctypeDeclHandler` | Callback invoked at the end of document-type declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetDoctypeDeclHandler ( XML_Parser parser , XML_StartDoctypeDeclHandler start , XML_EndDoctypeDeclHandler end )
```

**Native result:** `void`.

**Call shape [`XML_SetDoctypeDeclHandler`](../document.lm2#L68298):**

```lm2
document\markup\expat\XML_SetDoctypeDeclHandler(input_parser input_start input_end)
```

**C implementation:** [xmlparse.c:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2142)

Source: [expat.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-626) · [LMX adapter: document.lm2:68290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68290)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_3bfa2aea74fd02d2"></a>
## `XML_SetElementDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `eldecl` | `XML_ElementDeclHandler` | Callback for element-content model declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetElementDeclHandler ( XML_Parser parser , XML_ElementDeclHandler eldecl )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  fprintf(stderr, "Couldn't allocate memory for parser\n");
  return 1;
}

XML_SetUserData(parser, parser);
XML_SetElementDeclHandler(parser, handleElementDeclaration);

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
    return 1;
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_SetElementDeclHandler`](../document.lm2#L68139):**

```lm2
document\markup\expat\XML_SetElementDeclHandler(input_parser input_eldecl)
```

**C implementation:** [xmlparse.c:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2241)

Source: [expat.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-219) · [LMX adapter: document.lm2:68133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68133) · [element_declarations.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=en#line-200)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_2e2aa41854eb3787"></a>
## `XML_SetElementHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `start` | `XML_StartElementHandler` | Callback invoked at the start of elements. † |
| `end` | `XML_EndElementHandler` | Callback invoked at the end of elements. † |

```c
XMLPARSEAPI ( void ) XML_SetElementHandler ( XML_Parser parser , XML_StartElementHandler start , XML_EndElementHandler end )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  fprintf(stderr, "Couldn't allocate memory for parser\n");
  return 1;
}

XML_SetUserData(parser, &depth);
XML_SetElementHandler(parser, startElement, endElement);

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
    return 1;
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_SetElementHandler`](../document.lm2#L68322):**

```lm2
document\markup\expat\XML_SetElementHandler(input_parser input_start input_end)
```

**C implementation:** [xmlparse.c:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2061)

Source: [expat.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-579) · [LMX adapter: document.lm2:68314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68314) · [elements.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-87)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_f6690b77df546973"></a>
## `XML_SetEncoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `encoding` | `const: @XML_Char` | Explicit input character-encoding name, or null to use XML encoding detection where permitted. † |

**LMX result type:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_SetEncoding ( XML_Parser parser , const XML_Char * encoding )
```

**Native result:** `enum XML_Status`.

**Call shape [`XML_SetEncoding`](../document.lm2#L68666):**

```lm2
document\markup\expat\XML_SetEncoding(input_parser input_encoding)
```

**C implementation:** [xmlparse.c:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1693)

Source: [expat.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-718) · [LMX adapter: document.lm2:68658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68658)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dee98d1c89ec874d"></a>
## `XML_SetEndCdataSectionHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `end` | `XML_EndCdataSectionHandler` | Callback invoked at the end of CDATA sections. † |

```c
XMLPARSEAPI ( void ) XML_SetEndCdataSectionHandler ( XML_Parser parser , XML_EndCdataSectionHandler end )
```

**Native result:** `void`.

**Call shape [`XML_SetEndCdataSectionHandler`](../document.lm2#L68150):**

```lm2
document\markup\expat\XML_SetEndCdataSectionHandler(input_parser input_end)
```

**C implementation:** [xmlparse.c:2119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2119)

Source: [expat.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-608) · [LMX adapter: document.lm2:68144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68144)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_a6c38536e31815c5"></a>
## `XML_SetEndDoctypeDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `end` | `XML_EndDoctypeDeclHandler` | Callback invoked at the end of document-type declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetEndDoctypeDeclHandler ( XML_Parser parser , XML_EndDoctypeDeclHandler end )
```

**Native result:** `void`.

**Call shape [`XML_SetEndDoctypeDeclHandler`](../document.lm2#L68161):**

```lm2
document\markup\expat\XML_SetEndDoctypeDeclHandler(input_parser input_end)
```

**C implementation:** [xmlparse.c:2158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2158)

Source: [expat.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-634) · [LMX adapter: document.lm2:68155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68155)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_0d0ec409060bdff5"></a>
## `XML_SetEndElementHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_EndElementHandler` | Callback for closing element tags. † |

```c
XMLPARSEAPI ( void ) XML_SetEndElementHandler ( XML_Parser parser , XML_EndElementHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetEndElementHandler`](../document.lm2#L68172):**

```lm2
document\markup\expat\XML_SetEndElementHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2076)

Source: [expat.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-586) · [LMX adapter: document.lm2:68166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68166)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_484ddf04e0aaf05d"></a>
## `XML_SetEndNamespaceDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `end` | `XML_EndNamespaceDeclHandler` | Callback invoked at the end of namespace declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetEndNamespaceDeclHandler ( XML_Parser parser , XML_EndNamespaceDeclHandler end )
```

**Native result:** `void`.

**Call shape [`XML_SetEndNamespaceDeclHandler`](../document.lm2#L68183):**

```lm2
document\markup\expat\XML_SetEndNamespaceDeclHandler(input_parser input_end)
```

**C implementation:** [xmlparse.c:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2194)

Source: [expat.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-653) · [LMX adapter: document.lm2:68177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68177)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_965075ee6f9785fd"></a>
## `XML_SetEntityDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_EntityDeclHandler` | Callback for entity declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetEntityDeclHandler ( XML_Parser parser , XML_EntityDeclHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetEntityDeclHandler`](../document.lm2#L68194):**

```lm2
document\markup\expat\XML_SetEntityDeclHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2253)

Source: [expat.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-396) · [LMX adapter: document.lm2:68188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68188)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b25eff3919e44acf"></a>
## `XML_SetExternalEntityRefHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_ExternalEntityRefHandler` | Callback for references requiring external-entity input. † |

```c
XMLPARSEAPI ( void ) XML_SetExternalEntityRefHandler ( XML_Parser parser , XML_ExternalEntityRefHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetExternalEntityRefHandler`](../document.lm2#L68205):**

```lm2
document\markup\expat\XML_SetExternalEntityRefHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2208)

Source: [expat.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-661) · [LMX adapter: document.lm2:68199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68199)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1c22ae0285a72254"></a>
## `XML_SetExternalEntityRefHandlerArg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `arg` | `@` | Custom value passed in place of the parser pointer to external-entity callbacks. † |

```c
XMLPARSEAPI ( void ) XML_SetExternalEntityRefHandlerArg ( XML_Parser parser , void * arg )
```

**Native result:** `void`.

**Call shape [`XML_SetExternalEntityRefHandlerArg`](../document.lm2#L68588):**

```lm2
document\markup\expat\XML_SetExternalEntityRefHandlerArg(input_parser input_arg)
```

**C implementation:** [xmlparse.c:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2215)

Source: [expat.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-669) · [LMX adapter: document.lm2:68582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68582)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e3adcb4782dc1a7e"></a>
## `XML_SetHashSalt`

DEPRECATED since Expat 2.8.0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `hash_salt` | `ulong` | Salt value randomizing the parser's internal hash tables. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) XMLPARSEAPI ( int ) XML_SetHashSalt ( XML_Parser parser , unsigned long hash_salt )
```

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) int`.

**Call form `XML_SetHashSalt`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [xmlparse.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2311)

Source: [xmlparse.c:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2309) · [expat.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-934) · [LMX description: xlsxio_expat.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=en#line-136)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b6cc821d0286eb16"></a>
## `XML_SetHashSalt16Bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `entropy` | `const: @[]uint8_t` | Sixteen entropy bytes used to randomize the parser's hash state. † |

**LMX result type:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetHashSalt16Bytes ( XML_Parser parser , const uint8_t entropy [ 16 ] )
```

**Native result:** `XML_Bool`.

**Call shape [`XML_SetHashSalt16Bytes`](../document.lm2#L68426):**

```lm2
document\markup\expat\XML_SetHashSalt16Bytes(input_parser input_entropy)
```

<a id="worked-capi_b6cc821d0286eb16"></a>
**LMX example · `XML_SetHashSalt16Bytes`**

Collect the inputs of `XML_SetHashSalt16Bytes` in one method description.

```lm2
ReadXMLSetHashSalt16Bytes:
    document\markup\expat\XML_Parser: parser
    const: @[]uint8_t: entropy
    return: document\markup\expat\XML_Bool
    run:
        return: document\markup\expat\XML_SetHashSalt16Bytes(parser entropy)
```

Calling `run` yields a `XML_Bool` value that another method of the same input type can receive.

**C implementation:** [xmlparse.c:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2316)

Source: [expat.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-944) · [LMX adapter: document.lm2:68419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68419)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b250b4e07ab4975a"></a>
## `XML_SetNamespaceDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `start` | `XML_StartNamespaceDeclHandler` | Callback invoked at the start of namespace declarations. † |
| `end` | `XML_EndNamespaceDeclHandler` | Callback invoked at the end of namespace declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetNamespaceDeclHandler ( XML_Parser parser , XML_StartNamespaceDeclHandler start , XML_EndNamespaceDeclHandler end )
```

**Native result:** `void`.

**Call shape [`XML_SetNamespaceDeclHandler`](../document.lm2#L68346):**

```lm2
document\markup\expat\XML_SetNamespaceDeclHandler(input_parser input_start input_end)
```

**C implementation:** [xmlparse.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2177)

Source: [expat.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-644) · [LMX adapter: document.lm2:68338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68338)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_efdc3dc869b1a84d"></a>
## `XML_SetNotStandaloneHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_NotStandaloneHandler` | Callback for dependence on external declarations in a non-standalone document. † |

```c
XMLPARSEAPI ( void ) XML_SetNotStandaloneHandler ( XML_Parser parser , XML_NotStandaloneHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetNotStandaloneHandler`](../document.lm2#L68217):**

```lm2
document\markup\expat\XML_SetNotStandaloneHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2201)

Source: [expat.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-657) · [LMX adapter: document.lm2:68210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68210)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_ce7de13d8d9cda3a"></a>
## `XML_SetNotationDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_NotationDeclHandler` | Callback for notation declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetNotationDeclHandler ( XML_Parser parser , XML_NotationDeclHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetNotationDeclHandler`](../document.lm2#L68228):**

```lm2
document\markup\expat\XML_SetNotationDeclHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2171)

Source: [expat.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-641) · [LMX adapter: document.lm2:68222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68222)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_62c9b326f1331e78"></a>
## `XML_SetParamEntityParsing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `parsing` | `enum_XML_ParamEntityParsing` | Policy selecting whether parameter entities are never parsed, parsed unless standalone, or always parsed. † |

**LMX result type:** `int`.

```c
XMLPARSEAPI ( int ) XML_SetParamEntityParsing ( XML_Parser parser , enum XML_ParamEntityParsing parsing )
```

**Native result:** `int`.

**Call shape [`XML_SetParamEntityParsing`](../document.lm2#L68439):**

```lm2
document\markup\expat\XML_SetParamEntityParsing(input_parser input_parsing)
```

**C implementation:** [xmlparse.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2265)

Source: [expat.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-921) · [LMX adapter: document.lm2:68431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68431)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_eabd178e02e3e11f"></a>
## `XML_SetProcessingInstructionHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_ProcessingInstructionHandler` | Callback for processing instructions and their target/data. † |

```c
XMLPARSEAPI ( void ) XML_SetProcessingInstructionHandler ( XML_Parser parser , XML_ProcessingInstructionHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetProcessingInstructionHandler`](../document.lm2#L68239):**

```lm2
document\markup\expat\XML_SetProcessingInstructionHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2089)

Source: [expat.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-593) · [LMX adapter: document.lm2:68233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68233)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_f7993c84d3164ab8"></a>
## `XML_SetPropertyBool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `property` | `enum_XML_Parser_Property` | Parser-property identifier whose value type must match this accessor. † |
| `value` | `XML_Bool` | New value assigned to the selected parser property. † |

**LMX result type:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyBool ( XML_Parser parser , enum XML_Parser_Property property , XML_Bool value )
```

**Native result:** `enum XML_Prop_Error`.

**Call shape [`XML_SetPropertyBool`](../document.lm2#L68453):**

```lm2
document\markup\expat\XML_SetPropertyBool(input_parser input_property input_value)
```

**C implementation:** [xmlparse.c:3447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3447)

Source: [expat.h:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1116) · [LMX adapter: document.lm2:68444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68444)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_47372c1b3b48b66b"></a>
## `XML_SetPropertyDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `property` | `enum_XML_Parser_Property` | Parser-property identifier whose value type must match this accessor. † |
| `value` | `double` | New value assigned to the selected parser property. † |

**LMX result type:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyDouble ( XML_Parser parser , enum XML_Parser_Property property , double value )
```

**Native result:** `enum XML_Prop_Error`.

**Call shape [`XML_SetPropertyDouble`](../document.lm2#L68467):**

```lm2
document\markup\expat\XML_SetPropertyDouble(input_parser input_property input_value)
```

**C implementation:** [xmlparse.c:3470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3470)

Source: [expat.h:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1119) · [LMX adapter: document.lm2:68458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68458)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b64ff9a5959b8413"></a>
## `XML_SetPropertyUInt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `property` | `enum_XML_Parser_Property` | Parser-property identifier whose value type must match this accessor. † |
| `value` | `uint64_t` | New value assigned to the selected parser property. † |

**LMX result type:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyUInt64 ( XML_Parser parser , enum XML_Parser_Property property , uint64_t value )
```

**Native result:** `enum XML_Prop_Error`.

**Call shape [`XML_SetPropertyUInt64`](../document.lm2#L68523):**

```lm2
document\markup\expat\XML_SetPropertyUInt64(input_parser input_property input_value)
```

**C implementation:** [xmlparse.c:3499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3499)

Source: [expat.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1122) · [LMX adapter: document.lm2:68514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68514)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_8bf773e1af9d9c4d"></a>
## `XML_SetReparseDeferralEnabled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `enabled` | `XML_Bool` | True defers repeated parsing of unfinished large tokens until sufficient additional input arrives. † |

**LMX result type:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetReparseDeferralEnabled ( XML_Parser parser , XML_Bool enabled )
```

**Native result:** `XML_Bool`.

**Call shape [`XML_SetReparseDeferralEnabled`](../document.lm2#L68066):**

```lm2
document\markup\expat\XML_SetReparseDeferralEnabled(input_parser input_enabled)
```

**C implementation:** [xmlparse.c:3440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-3440)

Source: [expat.h:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-1151) · [LMX adapter: document.lm2:68058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68058)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1eeb86dc0a90d0ba"></a>
## `XML_SetReturnNSTriplet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `do_nst` | `int` | Nonzero includes the original namespace prefix in expanded name triplets. † |

```c
XMLPARSEAPI ( void ) XML_SetReturnNSTriplet ( XML_Parser parser , int do_nst )
```

**Native result:** `void`.

**Call shape [`XML_SetReturnNSTriplet`](../document.lm2#L68553):**

```lm2
document\markup\expat\XML_SetReturnNSTriplet(input_parser input_do_nst)
```

**C implementation:** [xmlparse.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2006)

Source: [expat.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-702) · [LMX adapter: document.lm2:68547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68547)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_ffeabc04a4a77d5b"></a>
## `XML_SetSkippedEntityHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_SkippedEntityHandler` | Callback for entity references skipped by the parser. † |

```c
XMLPARSEAPI ( void ) XML_SetSkippedEntityHandler ( XML_Parser parser , XML_SkippedEntityHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetSkippedEntityHandler`](../document.lm2#L68250):**

```lm2
document\markup\expat\XML_SetSkippedEntityHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2225)

Source: [expat.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-672) · [LMX adapter: document.lm2:68244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68244)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_08500afb4606471b"></a>
## `XML_SetStartCdataSectionHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `start` | `XML_StartCdataSectionHandler` | Callback invoked at the start of CDATA sections. † |

```c
XMLPARSEAPI ( void ) XML_SetStartCdataSectionHandler ( XML_Parser parser , XML_StartCdataSectionHandler start )
```

**Native result:** `void`.

**Call shape [`XML_SetStartCdataSectionHandler`](../document.lm2#L68261):**

```lm2
document\markup\expat\XML_SetStartCdataSectionHandler(input_parser input_start)
```

**C implementation:** [xmlparse.c:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2112)

Source: [expat.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-604) · [LMX adapter: document.lm2:68255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68255)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_854408799efbcc16"></a>
## `XML_SetStartDoctypeDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `start` | `XML_StartDoctypeDeclHandler` | Callback invoked at the start of document-type declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetStartDoctypeDeclHandler ( XML_Parser parser , XML_StartDoctypeDeclHandler start )
```

**Native result:** `void`.

**Call shape [`XML_SetStartDoctypeDeclHandler`](../document.lm2#L68285):**

```lm2
document\markup\expat\XML_SetStartDoctypeDeclHandler(input_parser input_start)
```

**C implementation:** [xmlparse.c:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2151)

Source: [expat.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-630) · [LMX adapter: document.lm2:68279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68279)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_28d1d33903a48ba3"></a>
## `XML_SetStartElementHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_StartElementHandler` | Callback for opening element tags and their attributes. † |

```c
XMLPARSEAPI ( void ) XML_SetStartElementHandler ( XML_Parser parser , XML_StartElementHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetStartElementHandler`](../document.lm2#L68309):**

```lm2
document\markup\expat\XML_SetStartElementHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2070)

Source: [expat.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-583) · [LMX adapter: document.lm2:68303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68303)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_a8d752857e97365f"></a>
## `XML_SetStartNamespaceDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `start` | `XML_StartNamespaceDeclHandler` | Callback invoked at the start of namespace declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetStartNamespaceDeclHandler ( XML_Parser parser , XML_StartNamespaceDeclHandler start )
```

**Native result:** `void`.

**Call shape [`XML_SetStartNamespaceDeclHandler`](../document.lm2#L68333):**

```lm2
document\markup\expat\XML_SetStartNamespaceDeclHandler(input_parser input_start)
```

**C implementation:** [xmlparse.c:2187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2187)

Source: [expat.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-649) · [LMX adapter: document.lm2:68327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68327)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_ffa691af2a3a42cc"></a>
## `XML_SetUnknownEncodingHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_UnknownEncodingHandler` | Callback for mapping an unrecognized encoding name to character-conversion information. † |
| `encodingHandlerData` | `@` | Application context passed to the unknown-encoding callback. † |

```c
XMLPARSEAPI ( void ) XML_SetUnknownEncodingHandler ( XML_Parser parser , XML_UnknownEncodingHandler handler , void * encodingHandlerData )
```

**Native result:** `void`.

**Call shape [`XML_SetUnknownEncodingHandler`](../document.lm2#L68360):**

```lm2
document\markup\expat\XML_SetUnknownEncodingHandler(input_parser input_handler input_encodingHandlerData)
```

**C implementation:** [xmlparse.c:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2232)

Source: [expat.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-676) · [LMX adapter: document.lm2:68351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68351)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_5ea75af69220e706"></a>
## `XML_SetUnparsedEntityDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `handler` | `XML_UnparsedEntityDeclHandler` | Callback for unparsed entity declarations. † |

```c
XMLPARSEAPI ( void ) XML_SetUnparsedEntityDeclHandler ( XML_Parser parser , XML_UnparsedEntityDeclHandler handler )
```

**Native result:** `void`.

**Call shape [`XML_SetUnparsedEntityDeclHandler`](../document.lm2#L68371):**

```lm2
document\markup\expat\XML_SetUnparsedEntityDeclHandler(input_parser input_handler)
```

**C implementation:** [xmlparse.c:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2164)

Source: [expat.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-637) · [LMX adapter: document.lm2:68365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68365)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_80fe0daacd35fea2"></a>
## `XML_SetUserData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `userData` | `@` | Application context forwarded to parser event callbacks. † |

```c
XMLPARSEAPI ( void ) XML_SetUserData ( XML_Parser parser , void * userData )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
if (! parser) {
  fprintf(stderr, "Couldn't allocate memory for parser\n");
  return 1;
}

XML_SetUserData(parser, &depth);
XML_SetElementHandler(parser, startElement, endElement);

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_SetUserData`](../document.lm2#L68608):**

```lm2
document\markup\expat\XML_SetUserData(input_parser input_userData)
```

**C implementation:** [xmlparse.c:2016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2016)

Source: [expat.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-706) · [LMX adapter: document.lm2:68602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68602) · [elements.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=en#line-86)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_ef0ebe7d44df20aa"></a>
## `XML_SetXmlDeclHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `xmldecl` | `XML_XmlDeclHandler` | Callback for XML declarations containing version, encoding and standalone information. † |

```c
XMLPARSEAPI ( void ) XML_SetXmlDeclHandler ( XML_Parser parser , XML_XmlDeclHandler xmldecl )
```

**Native result:** `void`.

**Call shape [`XML_SetXmlDeclHandler`](../document.lm2#L68383):**

```lm2
document\markup\expat\XML_SetXmlDeclHandler(input_parser input_xmldecl)
```

**C implementation:** [xmlparse.c:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2259)

Source: [expat.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-250) · [LMX adapter: document.lm2:68376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68376)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_0295af201fc02376"></a>
## `XML_StopParser`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `resumable` | `XML_Bool` | True suspends parsing for later resumption, while false aborts it permanently. † |

**LMX result type:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_StopParser ( XML_Parser parser , XML_Bool resumable )
```

**Native result:** `enum XML_Status`.

**Upstream usage excerpt:**

```c
                         XML_Content *model) {
  XML_Parser parser = userData;
  const bool success = dumpContentModel(name, model);
  XML_FreeContentModel(parser, model);
  if (! success) {
    XML_StopParser(parser, /* resumable= */ XML_FALSE);
  }
}

int
main(void) {
  XML_Parser parser = XML_ParserCreate(NULL);
  XML_Bool done;
```

Supply XML on standard input. Example license — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Call shape [`XML_StopParser`](../document.lm2#L68077):**

```lm2
document\markup\expat\XML_StopParser(input_parser input_resumable)
```

**C implementation:** [xmlparse.c:2845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-2845)

Source: [expat.h:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-838) · [LMX adapter: document.lm2:68070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68070) · [element_declarations.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=en#line-185)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b343026eaf45adf0"></a>
## `XML_UseForeignDTD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |
| `useDTD` | `XML_Bool` | True requests external-DTD processing even when no external subset is declared in the document. † |

**LMX result type:** `enum_XML_Error`.

```c
XMLPARSEAPI ( enum XML_Error ) XML_UseForeignDTD ( XML_Parser parser , XML_Bool useDTD )
```

**Native result:** `enum XML_Error`.

**Call shape [`XML_UseForeignDTD`](../document.lm2#L68089):**

```lm2
document\markup\expat\XML_UseForeignDTD(input_parser input_useDTD)
```

**C implementation:** [xmlparse.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1990)

Source: [expat.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-747) · [LMX adapter: document.lm2:68081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68081)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e8720628062353ae"></a>
## `XML_UseParserAsHandlerArg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `XML_Parser` | XML parser instance with its parsing state and registered handlers. † |

```c
XMLPARSEAPI ( void ) XML_UseParserAsHandlerArg ( XML_Parser parser )
```

**Native result:** `void`.

**Call shape [`XML_UseParserAsHandlerArg`](../document.lm2#L67852):**

```lm2
document\markup\expat\XML_UseParserAsHandlerArg(input_parser)
```

**C implementation:** [xmlparse.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=en#line-1984)

Source: [expat.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=en#line-725) · [LMX adapter: document.lm2:67838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-67838)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Expat (software)](https://en.wikipedia.org/wiki/Expat_%28software%29) · [Repository: expat](https://github.com/libexpat/libexpat)
