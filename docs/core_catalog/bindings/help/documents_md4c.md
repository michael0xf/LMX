# documents:md4c — method reference

Pinned source version: `v0.6.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_cc00007eea7cd145"></a>
## `md_html`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `c.lmx_documents_md4c_readonly_MD_CHAR_1575fb7c5c` | — |
| `input_size` | `c.MD_SIZE` | — |
| `process_output` | `c.lmx_documents_md4c_void_readonly_MD_CHAR_MD_SIZE_void_5b518aa4b7` | — |
| `userdata` | `@` | — |
| `parser_flags` | `unsigned` | — |
| `renderer_flags` | `unsigned` | — |

```c
int md_html ( const MD_CHAR * input , MD_SIZE input_size , void ( * process_output ) ( const MD_CHAR * , MD_SIZE , void * ) , void * userdata , unsigned parser_flags , unsigned renderer_flags )
```

Render Markdown into HTML.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Markdown из stdin или указанного файла.

**Call shape [`md_html`](../document.lm2#L62318):**

```lm2
document\markup\md4c\md_html(input_input input_input_size input_process_output input_userdata input_parser_flags input_renderer_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [md4c-html.h:43](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L43) · [md4c-html.h:59](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59) · [md2html.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/md4c/md2html/md2html.c#L178)


<a id="method-capi_30bf1b1fd3228f1f"></a>
## `md_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `c.lmx_documents_md4c_readonly_MD_CHAR_1575fb7c5c` | — |
| `size` | `c.MD_SIZE` | — |
| `parser` | `c.lmx_documents_md4c_readonly_MD_PARSER_2815142f06` | — |
| `userdata` | `@` | — |

```c
int md_parse ( const MD_CHAR * text , MD_SIZE size , const MD_PARSER * parser , void * userdata )
```

Parse the Markdown document stored in the string 'text' of size 'size'. The parser provides callbacks to be called during the parsing so the caller can render the document on the screen or convert the Markdown to another format.

Zero is returned on success. If a runtime error occurs (e.g. a memory
fails), -1 is returned. If the processing is aborted due any callback
returning non-zero, the return value of the callback is returned.

*****************
**  Public API  ***
******************

**Native result:** `int`.

**Call shape [`md_parse`](../document.lm2#L62337):**

```lm2
document\markup\md4c\md_parse(input_text input_size input_parser input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [md4c.c:7334](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.c#L7334) · [md4c.h:479](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L479) · [md4c.h:488](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)
