# documents:md4c — method reference

Pinned source version: `v0.6.0`. License: MIT.

<a id="example"></a>
## LMX example · `md_parse`

Pass the three bytes `# H` to MD4C. Configure the parser callbacks to collect events in `events` and return 0 to continue.

```lm2
ReadHeading:
    const: @document\markup\md4c\MD_CHAR: markdown
    const: @document\markup\md4c\MD_PARSER: parser
    @: events
    return: int
    run:
        document\markup\md4c\MD_SIZE: length := 3
        return: document\markup\md4c\md_parse(markdown length parser events)
```

Result 0 means success. Five events open the document and heading, deliver H and close the two structures.

[`md_parse`](#method-capi_30bf1b1fd3228f1f)

## Practical examples

- [Convert Markdown to HTML](#scenario-more_data_md4c_html)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_cc00007eea7cd145"></a>
## `md_html`

Render Markdown into HTML.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @MD_CHAR` | Markdown source text to render as HTML. † |
| `input_size` | `MD_SIZE` | Length or extent of the data referenced by `input`. † |
| `process_output` | `md_html_process_output_callback` | Callback consuming each generated HTML text fragment. † |
| `userdata` | `@` | Application-defined context associated with this operation or object. † |
| `parser_flags` | `uint` | Markdown dialect and parsing-extension option mask. † |
| `renderer_flags` | `uint` | HTML rendering options controlling output formatting and entity handling. † |

**LMX result type:** `int`.

```c
int md_html ( const MD_CHAR * input , MD_SIZE input_size , void ( * process_output ) ( const MD_CHAR * , MD_SIZE , void * ) , void * userdata , unsigned parser_flags , unsigned renderer_flags )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c

/* Parse the document. This shall call our callbacks provided via the
 * md_renderer_t structure. */
t0 = clock();

ret = md_html(buf_in.data, (MD_SIZE)buf_in.size, process_output,
            (void*) &buf_out, p_flags, r_flags);

t1 = clock();
if(ret != 0) {
    fprintf(stderr, "Parsing failed.\n");
    goto out;
}
```

Read Markdown from the named file or standard input. Example license — MIT.

**Call shape [`md_html`](../document.lm2#L69544):**

```lm2
document\markup\md4c\md_html(input_input input_input_size input_process_output input_userdata input_parser_flags input_renderer_flags)
```

<details>
<summary>Details from the library documentation</summary>

Note only contents of   tag is generated. Caller must generate
HTML header/footer manually before/after calling md_html().

Params input and input_size specify the Markdown input.
Callback process_output() gets called with chunks of HTML output.
(Typical implementation may just output the bytes to a file or append to
some buffer).
Param userdata is just propagated back to process_output() callback.
Param parser_flags are flags from md4c.h propagated to md_parse().
Param render_flags is bitmask of MD_HTML_FLAG_xxxx.

Returns -1 on error (if md_parse() fails.)
Returns 0 on success.

</details>

**C implementation:** [md4c-html.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.c&lang=en#line-618)

Source: [md4c-html.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-43) · [LMX adapter: document.lm2:69528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69528) · [md4c-html.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-59) · [LMX adapter: document.lm2:69528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69528) · [md2html.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmd4c%2Fmd2html%2Fmd2html.c&lang=en#line-178)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown) · [C source: md4c-html.h:59 (md4c: md_html)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-59) · [LMX adapter: document.lm2:69528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69528)

<a id="scenario-more_data_md4c_html"></a>
**Convert Markdown to HTML**

Convert a paragraph containing emphasis and an ampersand. The output callback collects HTML chunks in a bounded buffer and checks space before each copy.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_md4c.lm2"

Md4CHtml:
    return: int
    run:
        []char: markdown := "Hello **world** & friends.\n\0"
        Md4cNative\OutputBuffer: output
        Standard\memset(@output, 0, sizeof(output))
        Standard\assert(document\markup\md_html(@markdown[0], (cast: (document\markup\md4c\MD_SIZE) Standard\strlen(@markdown[0])), Md4cNative\outputCallback(), @output, 0, 0) = 0)
        Standard\assert(Standard\strcmp(@output\text[0], "<p>Hello <strong>world</strong> &amp; friends.</p>\n") = 0)
        Standard\puts("<p>Hello <strong>world</strong> &amp; friends.</p>")
        return: 0
```

The result contains strong for emphasis and &amp; for the ampersand. Comparing the complete string also checks its trailing newline.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_md4c_html.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_md4c_html.lm3&lang=en&ref=main#line-1)


<a id="method-capi_30bf1b1fd3228f1f"></a>
## `md_parse`

Parse the Markdown document stored in the string 'text' of size 'size'. The parser provides callbacks to be called during the parsing so the caller can render the document on the screen or convert the Markdown to another format.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const: @MD_CHAR` | Markdown source text parsed into block and span events. † |
| `size` | `MD_SIZE` | Number of source character units supplied to the Markdown parser. † |
| `parser` | `const: @MD_PARSER` | Parser configuration containing dialect flags and block, span, text and diagnostic callbacks. † |
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int md_parse ( const MD_CHAR * text , MD_SIZE size , const MD_PARSER * parser , void * userdata )
```

**Native result:** `int`.

**Call shape [`md_parse`](../document.lm2#L69564):**

```lm2
document\markup\md4c\md_parse(input_text input_size input_parser input_userdata)
```

<details>
<summary>Details from the library documentation</summary>

Zero is returned on success. If a runtime error occurs (e.g. a memory
fails), -1 is returned. If the processing is aborted due any callback
returning non-zero, the return value of the callback is returned.

*****************
**  Public API  ***
******************

</details>

**C implementation:** [md4c.c:7339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=en#line-7339)

Source: [md4c.c:7334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.c&lang=en#line-7334) · [md4c.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=en#line-479) · [LMX adapter: document.lm2:69549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69549) · [md4c.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=en#line-488) · [LMX adapter: document.lm2:69549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69549)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown) · [C source: md4c.h:488 (md4c: md_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=en#line-488) · [LMX adapter: document.lm2:69549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69549)
