# Configuration formats

Configuration formats — the gb, inih, LibYAML and tomlc99 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\config`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22619) | Memory, strings, containers, files and system services. |
| LibYAML | [Help](../../docs/core_catalog/bindings/documents_libyaml.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22809) | YAML scanning, parsing and emitting with explicit parser/emitter and event lifetimes. |
| tomlc99 | [Help](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L23642) | Parse TOML configuration tables and inspect their typed values; parsed arrays borrow their owning TOML table. |
| inih | [Help](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22694) | INI parsing calls a synchronous handler for parsed entries and reports the first malformed line. |

## Contents

- [Configuration parsing and reading](#purpose-parsing)
- [Value lookup and conversion](#purpose-lookup)
- [Updating and writing](#purpose-update)
- [Objects, arrays and resources](#purpose-structure)

<a id="purpose-parsing"></a>
## Configuration parsing and reading

INI delivers key–value pairs to a handler. TOML returns a table tree, while YAML can expose tokens, events or a whole document; choose the parsing model before consuming input.

| Arguments | Meaning and use |
| --- | --- |
| `parser`, `document`, `event`, `token` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `handler`, `user`, `data`, `file`, `string`, `filename`, `handler_func`, `input` | Input text with its length, a file or a read callback. An INI handler receives section/key/value and the supplied user state. |
| `errbuf`, `errbufsz`, `err`, `encoding` | Error-text storage and capacity or an error object; encoding selects the YAML input encoding. |

- [`document\config\ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L22647)

  **Call shape [`gb_ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L22647):**

  ```lm2
  document\config\gb\ini_error_string(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245)

  Source: [gb_ini.h:245](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f7a5b65cecd0b080).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_ini_error_string](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L245)

- [`document\config\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22671)

  **Call shape [`gb_ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22671):**

  ```lm2
  document\config\gb\ini_parse(input_filename input_handler_func input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb_ini.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-333)

  Source: [gb_ini.h:242](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1c8fd6913e4e8f25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_ini_parse](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L242)

- [`document\config\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22685)

  **Call shape [`gb_ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22685):**

  ```lm2
  document\config\gb\ini_parse_file(input_file input_handler_func input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb_ini.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-347)

  Source: [gb_ini.h:243](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_475832fbac434872).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_ini_parse_file](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L243)

- [`document\config\inih\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22729)

  Parse given INI-style file. May have [section]s, name=value pairs (whitespace stripped), and comments starting with ';' (semicolon). Section is "" if name=value pair parsed before any section heading. name:value pairs are also supported as a concession to Python's configparser.

  **Call shape [`ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22729):**

  ```lm2
  document\config\inih\ini_parse(input_filename input_handler input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ini.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-280)

  Source: [ini.c:279](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L279) · [ini.h:69](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_a7d97347b980a1f3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [Repository: inih: ini_parse](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L82)

- [`document\config\inih\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22796)

  Same as ini_parse(), but takes a FILE* instead of filename. This doesn't close the file when it's finished -- the caller must do that.

  **Call shape [`ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22796):**

  ```lm2
  document\config\inih\ini_parse_file(input_file input_handler input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ini.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-273)

  Source: [ini.c:272](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L272) · [ini.h:84](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_9a260b6f922c351c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [Repository: inih: ini_parse_file](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L86)

- [`document\config\ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L22780)

  Same as ini_parse(), but takes an ini_reader function pointer instead of filename. Used for implementing custom or string-based I/O (see also ini_parse_string).

  **Call shape [`ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L22780):**

  ```lm2
  document\config\inih\ini_parse_stream(input_reader input_stream input_handler input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ini.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-95)

  Source: [ini.c:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L94) · [ini.h:88](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_40fc52218d9c1768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [Repository: inih: ini_parse_stream](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L91)

- [`document\config\ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L22744)

  Same as ini_parse(), but takes a zero-terminated string with the INI data instead of a file. Useful for parsing INI data from a network socket or which is already in memory.

  **Call shape [`ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L22744):**

  ```lm2
  document\config\inih\ini_parse_string(input_string input_handler input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ini.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-321)

  Source: [ini.c:320](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L320) · [ini.h:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_1117ef09b39579e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [Repository: inih: ini_parse_string](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L97)

- [`document\config\ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L22762)

  Same as ini_parse_string(), but takes a string and its length, avoiding strlen(). Useful for parsing INI data from a network socket or which is already in memory, or interfacing with C++ std::string_view.

  **Call shape [`ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L22762):**

  ```lm2
  document\config\inih\ini_parse_string_length(input_string input_length input_handler input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ini.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-326)

  Source: [ini.c:325](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L325) · [ini.h:99](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_9e33c6ee265ffd85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [Repository: inih: ini_parse_string_length](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L102)

- [`document\config\toml_parse`](../../docs/core_catalog/bindings/document.lm2#L23731)

  Parse a string containing the full config. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

  **Call shape [`toml_parse`](../../docs/core_catalog/bindings/document.lm2#L23731):**

  ```lm2
  document\config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1402)

  Source: [toml.h:51](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L51) · [toml.h:55](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_e9da4580c34079bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_parse](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L55)

- [`document\config\toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23715)

  Parse a file. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

  **Upstream usage excerpt:**

  ```c
  }

  static void cat(FILE *fp) {
    char errbuf[200];

    toml_table_t *tab = toml_parse_file(fp, errbuf, sizeof(errbuf));
    if (!tab) {
      fprintf(stderr, "ERROR: %s\n", errbuf);
      exit(1);
    }

    print_table(tab);
    printf("\n");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23715):**

  ```lm2
  document\config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1480)

  Source: [toml.h:46](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L46) · [toml.h:49](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_a7e2c8a4373ace87).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_parse_file](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L49)

- [`document\config\yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23385)

  **Upstream usage excerpt:**

  ```c

          if (!yaml_emitter_emit(&emitter, &event))
              goto emitter_error;
      }

      yaml_parser_delete(&parser);
      yaml_emitter_delete(&emitter);

      return 0;

  parser_error:

      /* Display a parser error message. */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23385):**

  ```lm2
  document\config\libyaml\yaml_parser_delete(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-220)

  Source: [yaml.h:1332](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1332) · [example-reformatter.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_ff77ab45a161a1e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1332)

- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23377)

  **Upstream usage excerpt:**

  ```c
      return 0;
  }

  /* Initialize the parser and emitter objects. */

  if (!yaml_parser_initialize(&parser))
      goto parser_error;

  if (!yaml_emitter_initialize(&emitter))
      goto emitter_error;

  /* Set the parser parameters. */

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23377):**

  ```lm2
  document\config\libyaml\yaml_parser_initialize(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-177)

  Source: [yaml.h:1323](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1323) · [example-reformatter.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_0b9aafe4da5a38ce).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1323)

- [`document\config\yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23210)

  **Call shape [`yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23210):**

  ```lm2
  document\config\libyaml\yaml_parser_load(input_parser input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [loader.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=en#line-87)

  Source: [yaml.h:1457](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1457) · [yaml.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1451)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_123d0afba056685c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_load](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1457)

- [`document\config\yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23222)

  **Upstream usage excerpt:**

  ```c

  while (!done)
  {
      /* Get the next event. */

      if (!yaml_parser_parse(&parser, &event))
          goto parser_error;

      /* Check if this is the stream end. */

      if (event.type == YAML_STREAM_END_EVENT) {
          done = 1;
      }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23222):**

  ```lm2
  document\config\libyaml\yaml_parser_parse(input_parser input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-189)

  Source: [yaml.h:1432](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1432) · [example-reformatter.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_3c71e56ca4bb5cc4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_parse](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1432)

- [`document\config\yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23247)

  **Call shape [`yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23247):**

  ```lm2
  document\config\libyaml\yaml_parser_scan(input_parser input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scanner.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=en#line-749)

  Source: [yaml.h:1408](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1408) · [yaml.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1401)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1d61867547553cc2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_scan](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1408)

- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23258)

  **Call shape [`yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23258):**

  ```lm2
  document\config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-342)

  Source: [yaml.h:1384](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1384) · [yaml.h:1380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1380)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_4fd6a018efd7f0d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_set_encoding](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1384)

- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23235)

  **Call shape [`yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23235):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-326)

  Source: [yaml.h:1373](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1373) · [yaml.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1368)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1c3463a2b87c72db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_set_input](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1373)

- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23198)

  **Upstream usage excerpt:**

  ```c
  if (!yaml_emitter_initialize(&emitter))
      goto emitter_error;

  /* Set the parser parameters. */

  yaml_parser_set_input_file(&parser, stdin);

  /* Set the emitter parameters. */

  yaml_emitter_set_output_file(&emitter, stdout);

  yaml_emitter_set_canonical(&emitter, canonical);
  yaml_emitter_set_unicode(&emitter, unicode);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23198):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_file(input_parser input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-309)

  Source: [yaml.h:1361](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1361) · [example-reformatter.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_4cb66fe9f4078aed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_set_input_file](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1361)

- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23187)

  **Call shape [`yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23187):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-289)

  Source: [yaml.h:1347](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1347) · [yaml.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1342)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_a8565292d2ff7967).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_parser_set_input_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1347)

<a id="example-capi_1117ef09b39579e4"></a>
### Call template: `document\config\ini_parse_string`

Parse [app] followed by an unterminated [broken section header and check that the error line is 2.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: string
        document\config\inih\ini_handler: handler
        @: user
        return: int
        run:
            return: document\config\ini_parse_string(string handler user)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `string` | A NUL-terminated input containing the exact bytes [app], newline, [broken, newline. |
| `handler` | An admitted synchronous ini_handler compatible with the selected INI_HANDLER_LINENO profile; it returns success immediately for any valid callback. |
| `user` | A valid fixture-owned callback context, or an admitted null pointer if the handler ignores user. |

Conditions of this example:

- The malformed second line lacks ']'; this oracle does not depend on whether bare key names are permitted.
- The callback is a C-callable synchronous computation and does not wait for an asynchronous Message result.
- The input and callback context are borrowed for the parse. Copy any strings the handler needs to retain beyond its invocation.

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L72)

Test execution status: `NOT_RUN`.

<a id="purpose-lookup"></a>
## Value lookup and conversion

TOML distinguishes table-key lookup from array-index access. Typed queries check the value representation; key presence and successful conversion are separate checks.

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `document`, `event`, `tab` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `idx`, `key`, `index`, `anchor` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |

- [`document\config\toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L23744)

  ... retrieve array or table using index.

  **Upstream usage excerpt:**

  ```c

  const int n = toml_array_nelem(curarr);
  for (int i = 0; i < n; i++) {
    printf("%s", i > 0 ? "," : "");

    if (0 != (arr = toml_array_at(curarr, i))) {
      print_array(arr);
      continue;
    }

    if (0 != (tab = toml_table_at(curarr, i))) {
      print_table(tab);
      continue;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L23744):**

  ```lm2
  document\config\tomlc99\toml_array_at(input_arr input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1956)

  Source: [toml.h:102](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L102) · [toml.h:103](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_9210f89c0c483df3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L103)

- [`document\config\toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L23994)

  For array kind 'v'alue, return the type of values i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0 if unknown

  **Call shape [`toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L23994):**

  ```lm2
  document\config\tomlc99\toml_array_type(input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1930)

  Source: [toml.h:132](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L132) · [toml.h:136](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_637e536d5d965baf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_type](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L136)

- [`document\config\toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L23766)

  **Upstream usage excerpt:**

  ```c
    printf(",\n");
    free(d.u.s);
    continue;
  }

  d = toml_bool_at(curarr, i);
  if (d.ok) {
    prindent();
    printf("%s,\n", d.u.b ? "true" : "false");
    continue;
  }

  d = toml_int_at(curarr, i);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L23766):**

  ```lm2
  document\config\tomlc99\toml_bool_at(input_arr input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2272)

  Source: [toml.h:98](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L98) · [toml_cat.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_b4e770b49faa2f07).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_bool_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L98)

- [`document\config\toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L23772)

  **Upstream usage excerpt:**

  ```c
    prindent();
    printf("%" PRId64 ",\n", d.u.i);
    continue;
  }

  d = toml_double_at(curarr, i);
  if (d.ok) {
    prindent();
    printf("%f,\n", d.u.d);
    continue;
  }

  d = toml_timestamp_at(curarr, i);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L23772):**

  ```lm2
  document\config\tomlc99\toml_double_at(input_arr input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2286)

  Source: [toml.h:100](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L100) · [toml_cat.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f21c5d51df147b8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_double_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L100)

- [`document\config\toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L23778)

  **Upstream usage excerpt:**

  ```c
    prindent();
    printf("%s,\n", d.u.b ? "true" : "false");
    continue;
  }

  d = toml_int_at(curarr, i);
  if (d.ok) {
    prindent();
    printf("%" PRId64 ",\n", d.u.i);
    continue;
  }

  d = toml_double_at(curarr, i);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L23778):**

  ```lm2
  document\config\tomlc99\toml_int_at(input_arr input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2279)

  Source: [toml.h:99](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L99) · [toml_cat.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_4374b2a1f03ccada).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_int_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L99)

- [`document\config\toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L23851)

  ... returns 1 if key exists in tab, 0 otherwise

  **Call shape [`toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L23851):**

  ```lm2
  document\config\tomlc99\toml_key_exists(input_tab input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1880)

  Source: [toml.h:109](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L109) · [toml.h:110](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_59e49fa8ca06d773).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_key_exists](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L110)

- [`document\config\toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L23802)

  **Upstream usage excerpt:**

  ```c
  if (0 != (tab = toml_table_at(curarr, i))) {
    print_table(tab);
    continue;
  }

  raw = toml_raw_at(curarr, i);
  if (raw) {
    print_raw(raw);
    continue;
  }

  fflush(stdout);
  fprintf(stderr, "ERROR: unable to decode value in array\n");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L23802):**

  ```lm2
  document\config\tomlc99\toml_raw_at(input_arr input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1924)

  Source: [toml.h:167](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L167) · [toml_json.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_ac66702396f1ee0a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_raw_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L167)

- [`document\config\toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L23785)

  ... retrieve values using index.

  **Upstream usage excerpt:**

  ```c
    prindent();
    printf("},\n");
    continue;
  }

  d = toml_string_at(curarr, i);
  if (d.ok) {
    prindent();
    print_string(d.u.s);
    printf(",\n");
    free(d.u.s);
    continue;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L23785):**

  ```lm2
  document\config\tomlc99\toml_string_at(input_arr input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2265)

  Source: [toml.h:96](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L96) · [toml.h:97](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_01b0211771c2d7b3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_string_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L97)

- [`document\config\toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L23755)

  **Upstream usage excerpt:**

  ```c
  static void print_table_array(toml_array_t *curarr) {
    int i;
    toml_table_t *tab;

    printf("[");
    for (i = 0; 0 != (tab = toml_table_at(curarr, i)); i++) {
      printf("%s", i > 0 ? "," : "");
      print_table(tab);
    }
    printf("]");
  }

  static void print_array(toml_array_t *curarr) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L23755):**

  ```lm2
  document\config\tomlc99\toml_table_at(input_arr input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1960)

  Source: [toml.h:104](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L104) · [toml_json.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_84c3a3ce64cc9632).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L104)

- [`document\config\toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L23791)

  **Upstream usage excerpt:**

  ```c
    prindent();
    printf("%f,\n", d.u.d);
    continue;
  }

  d = toml_timestamp_at(curarr, i);
  if (d.ok) {
    prindent();
    print_timestamp(d);
    printf(",\n");
    free(d.u.ts);
    continue;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L23791):**

  ```lm2
  document\config\tomlc99\toml_timestamp_at(input_arr input_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2293)

  Source: [toml.h:101](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L101) · [toml_cat.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_c38484a05faf165c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_timestamp_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L101)

- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23084)

  **Call shape [`yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23084):**

  ```lm2
  document\config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-797)

  Source: [yaml.h:555](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L555) · [yaml.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_aa8772a89603b566).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_alias_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L555)

- [`document\config\yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L22838)

  **Call shape [`yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L22838):**

  ```lm2
  document\config\libyaml\yaml_document_get_node(input_document input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1165)

  Source: [yaml.h:862](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L862) · [yaml.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L855)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_374859ede9aab319).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_get_node](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L862)

- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23298)

  **Call shape [`yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23298):**

  ```lm2
  document\config\libyaml\yaml_document_get_root_node(input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1180)

  Source: [yaml.h:881](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L881) · [yaml.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L875)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_407a4af8de805eae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_get_root_node](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L881)

- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23275)

  **Call shape [`yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23275):**

  ```lm2
  document\config\libyaml\yaml_get_max_nest_level()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [parser.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-172)

  Source: [yaml.h:1477](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1477)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1a91736824a0826b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_get_max_nest_level](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1477)

- [`document\config\yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23288)

  **Call shape [`yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23288):**

  ```lm2
  document\config\libyaml\yaml_get_version(input_major input_minor input_patch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-19)

  Source: [yaml.h:70](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L70) · [yaml.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_c51473f694120975).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_get_version](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L70)

- [`document\config\yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23267)

  **Call shape [`yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23267):**

  ```lm2
  document\config\libyaml\yaml_get_version_string()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [api.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-9)

  Source: [yaml.h:59](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_fe32af449fdb6bfb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_get_version_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L59)

<a id="example-capi_1a91736824a0826b"></a>
### Example: `document\config\yaml_get_max_nest_level`

Read the default nesting limit of the pinned parser.

```lm2
Examples:
    usage:
        return: int
        run:
            return: document\config\yaml_get_max_nest_level()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_documents_libyaml\Examples\usage\run()
```

Conditions of this example:

- Run in a fresh library context before any yaml_set_max_nest_level call.
- Admit YAML_DECLARE(int) as the exact signed-int return ABI before extracting the primitive result.

The check expects the native result: `1000`.

[LMX example](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L43) · [LMX test](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L55)

Test execution status: `NOT_RUN`.

<a id="purpose-update"></a>
## Updating and writing

Build a YAML document from scalars, sequences and mappings, then pass it to the emitter. Emitter options control width, indentation and representation; cleanup releases the associated objects.

| Arguments | Meaning and use |
| --- | --- |
| `emitter`, `document`, `event`, `token` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `value`, `length`, `output`, `size`, `size_written`, `file`, `handler`, `data` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `style`, `canonical`, `encoding`, `indent`, `width`, `line_break`, `unicode` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L23671)

  **Call shape [`toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L23671):**

  ```lm2
  document\config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-41)

  Source: [toml.h:158](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_6addb3a4df304d5a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_set_memutil](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L158)

- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L22900)

  **Call shape [`yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L22900):**

  ```lm2
  document\config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1290)

  Source: [yaml.h:931](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L931) · [yaml.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L923)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d208e0a9f6c2cf40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_add_mapping](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L931)

- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L22886)

  **Call shape [`yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L22886):**

  ```lm2
  document\config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1195)

  Source: [yaml.h:898](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L898) · [yaml.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L888)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_75203c21606f8642).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_add_scalar](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L898)

- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L22914)

  **Call shape [`yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L22914):**

  ```lm2
  document\config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1245)

  Source: [yaml.h:915](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L915) · [yaml.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L907)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_616ae835c8c7f099).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_add_sequence](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L915)

- [`document\config\yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23306)

  **Call shape [`yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23306):**

  ```lm2
  document\config\libyaml\yaml_document_delete(input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1123)

  Source: [yaml.h:847](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L847) · [yaml.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L843)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2d3a77310999549b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L847)

- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23339)

  **Upstream usage excerpt:**

  ```c
          if (!yaml_emitter_emit(&emitter, &event))
              goto emitter_error;
      }

      yaml_parser_delete(&parser);
      yaml_emitter_delete(&emitter);

      return 0;

  parser_error:

      /* Display a parser error message. */

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23339):**

  ```lm2
  document\config\libyaml\yaml_emitter_delete(input_emitter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-392)

  Source: [yaml.h:1833](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1833) · [example-reformatter.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_026502298859ccb8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1833)

- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23013)

  **Call shape [`yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23013):**

  ```lm2
  document\config\libyaml\yaml_emitter_dump(input_emitter input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dumper.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-112)

  Source: [yaml.h:1999](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1999) · [yaml.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1993)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_519ad1ebd882cc1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_dump](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1999)

- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23049)

  **Call shape [`yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23049):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-572)

  Source: [yaml.h:1939](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1939) · [yaml.h:1934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1934)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_47cd6092b191ed54).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_break](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1939)

- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L22945)

  **Upstream usage excerpt:**

  ```c

  /* Set the emitter parameters. */

  yaml_emitter_set_output_file(&emitter, stdout);

  yaml_emitter_set_canonical(&emitter, canonical);
  yaml_emitter_set_unicode(&emitter, unicode);

  /* The main loop. */

  while (!done)
  {
      /* Get the next event. */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L22945):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-524)

  Source: [yaml.h:1899](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1899) · [example-reformatter.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_0daf0d54090aca0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_canonical](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1899)

- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23060)

  **Call shape [`yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23060):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-511)

  Source: [yaml.h:1888](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1888) · [yaml.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1883)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2f7502fa4e4616bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_encoding](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1888)

- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L22955)

  **Call shape [`yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L22955):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-536)

  Source: [yaml.h:1909](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1909) · [yaml.h:1904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1904)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_3ef51ff19062bd6d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_indent](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1909)

- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23038)

  **Call shape [`yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23038):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-495)

  Source: [yaml.h:1877](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1877) · [yaml.h:1872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1872)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_a3553ff50ea31b1a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_output](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1877)

- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L22986)

  **Upstream usage excerpt:**

  ```c

  yaml_parser_set_input_file(&parser, stdin);

  /* Set the emitter parameters. */

  yaml_emitter_set_output_file(&emitter, stdout);

  yaml_emitter_set_canonical(&emitter, canonical);
  yaml_emitter_set_unicode(&emitter, unicode);

  /* The main loop. */

  while (!done)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L22986):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-478)

  Source: [yaml.h:1865](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1865) · [example-reformatter.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_298c088b0780f441).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_output_file](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1865)

- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23001)

  **Call shape [`yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23001):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-457)

  Source: [yaml.h:1851](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1851) · [yaml.h:1843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1843)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b87d3db75bc675f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_output_string](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1851)

- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L22965)

  **Upstream usage excerpt:**

  ```c
  /* Set the emitter parameters. */

  yaml_emitter_set_output_file(&emitter, stdout);

  yaml_emitter_set_canonical(&emitter, canonical);
  yaml_emitter_set_unicode(&emitter, unicode);

  /* The main loop. */

  while (!done)
  {
      /* Get the next event. */

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L22965):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-560)

  Source: [yaml.h:1929](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1929) · [example-reformatter.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d7e71f1a79311bca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_unicode](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1929)

- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L22975)

  **Call shape [`yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L22975):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_width(input_emitter input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-548)

  Source: [yaml.h:1919](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1919) · [yaml.h:1914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1914)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f3e7d40768469049).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_set_width](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1919)

- [`document\config\yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23367)

  **Call shape [`yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23367):**

  ```lm2
  document\config\libyaml\yaml_event_delete(input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-985)

  Source: [yaml.h:657](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L657) · [yaml.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_5adb1a7fb7cbbba3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_event_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L657)

- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L22826)

  **Call shape [`yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L22826):**

  ```lm2
  document\config\libyaml\yaml_set_max_nest_level(input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-179)

  Source: [yaml.h:1491](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1491) · [yaml.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1487)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b61e8c0853d4a3dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_set_max_nest_level](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1491)

- [`document\config\yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23394)

  **Call shape [`yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23394):**

  ```lm2
  document\config\libyaml\yaml_token_delete(input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-584)

  Source: [yaml.h:345](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L345) · [yaml.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_41d5ade9f8a89567).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_token_delete](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L345)

<a id="purpose-structure"></a>
## Objects, arrays and resources

Traverse TOML tables and arrays within their parsed document. YAML sequence items and mapping pairs connect nodes; deleting the document releases those nodes.

| Arguments | Meaning and use |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |
| `value`, `length` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L23863)

  .. retrieve array or table using key.

  **Upstream usage excerpt:**

  ```c
    print_escape_string(key);
    printf("\":");

    if (0 != (raw = toml_raw_in(curtab, key))) {
      print_raw(raw);
    } else if (0 != (arr = toml_array_in(curtab, key))) {
      print_array(arr);
    } else if (0 != (tab = toml_table_in(curtab, key))) {
      print_table(tab);
    } else {
      abort();
    }
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L23863):**

  ```lm2
  document\config\tomlc99\toml_array_in(input_tab input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1906)

  Source: [toml.h:120](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L120) · [toml.h:121](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_77e21fd890345d6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L121)

- [`document\config\toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24004)

  Return the key of an array

  **Call shape [`toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24004):**

  ```lm2
  document\config\tomlc99\toml_array_key(input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1942)

  Source: [toml.h:138](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L138) · [toml.h:139](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_9f74ed88731bde31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_key](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L139)

- [`document\config\toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L23987)

  Return the array kind: 't'able, 'a'rray, 'v'alue, 'm'ixed

  **Upstream usage excerpt:**

  ```c
    }
    printf("]");
  }

  static void print_array(toml_array_t *curarr) {
    if (toml_array_kind(curarr) == 't') {
      print_table_array(curarr);
      return;
    }

    printf("[");

    const char *raw;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L23987):**

  ```lm2
  document\config\tomlc99\toml_array_kind(input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1928)

  Source: [toml.h:129](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L129) · [toml.h:130](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_6bac848a8e56de2f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_kind](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L130)

- [`document\config\toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24014)

  ... retrieve size of array.

  **Upstream usage excerpt:**

  ```c

  const char *raw;
  toml_array_t *arr;
  toml_table_t *tab;

  const int n = toml_array_nelem(curarr);
  for (int i = 0; i < n; i++) {
    printf("%s", i > 0 ? "," : "");

    if (0 != (arr = toml_array_at(curarr, i))) {
      print_array(arr);
      continue;
    }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24014):**

  ```lm2
  document\config\tomlc99\toml_array_nelem(input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1940)

  Source: [toml.h:94](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L94) · [toml.h:95](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f17a05b71ce615c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_array_nelem](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L95)

- [`document\config\toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L23814)

  **Upstream usage excerpt:**

  ```c
    printf(",\n");
    free(d.u.s);
    continue;
  }

  d = toml_bool_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = %s,\n", key, d.u.b ? "true" : "false");
    continue;
  }

  d = toml_int_in(curtab, key);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L23814):**

  ```lm2
  document\config\tomlc99\toml_bool_in(input_arr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2333)

  Source: [toml.h:114](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L114) · [toml_cat.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_ea0cd8ac819a0185).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_bool_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L114)

- [`document\config\toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L23820)

  **Upstream usage excerpt:**

  ```c
    prindent();
    printf("%s = %" PRId64 ",\n", key, d.u.i);
    continue;
  }

  d = toml_double_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = %f,\n", key, d.u.d);
    continue;
  }

  d = toml_timestamp_in(curtab, key);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L23820):**

  ```lm2
  document\config\tomlc99\toml_double_in(input_arr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2347)

  Source: [toml.h:116](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L116) · [toml_cat.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_730875c89f027077).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_double_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L116)

- [`document\config\toml_free`](../../docs/core_catalog/bindings/document.lm2#L24058)

  Free the table returned by toml_parse() or toml_parse_file(). Once this function is called, any handles accessed through this tab directly or indirectly are no longer valid.

  **Upstream usage excerpt:**

  ```c
    }

    print_table(tab);
    printf("\n");

    toml_free(tab);
  }

  int main(int argc, const char *argv[]) {
    int i;
    if (argc == 1) {
      cat(stdin);
    } else {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_free`](../../docs/core_catalog/bindings/document.lm2#L24058):**

  ```lm2
  document\config\tomlc99\toml_free(input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1583)

  Source: [toml.h:58](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L58) · [toml.h:62](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_7a6fd6cc0cb8d1f7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_free](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L62)

- [`document\config\toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L23826)

  **Upstream usage excerpt:**

  ```c
    prindent();
    printf("%s = %s,\n", key, d.u.b ? "true" : "false");
    continue;
  }

  d = toml_int_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = %" PRId64 ",\n", key, d.u.i);
    continue;
  }

  d = toml_double_in(curtab, key);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L23826):**

  ```lm2
  document\config\tomlc99\toml_int_in(input_arr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2340)

  Source: [toml.h:115](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L115) · [toml_cat.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_bb64740d2b42fc09).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_int_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L115)

- [`document\config\toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L23898)

  ... retrieve the key in table at keyidx. Return 0 if out of range.

  **Upstream usage excerpt:**

  ```c
  const char *raw;
  toml_array_t *arr;
  toml_table_t *tab;

  printf("{");
  for (i = 0; 0 != (key = toml_key_in(curtab, i)); i++) {

    printf("%s\"", i > 0 ? "," : "");
    print_escape_string(key);
    printf("\":");

    if (0 != (raw = toml_raw_in(curtab, key))) {
      print_raw(raw);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L23898):**

  ```lm2
  document\config\tomlc99\toml_key_in(input_tab input_keyidx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1865)

  Source: [toml.h:107](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L107) · [toml.h:108](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_013ef6d12a9986db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_key_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L108)

- [`document\config\toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L23885)

  **Upstream usage excerpt:**

  ```c

  printf("%s\"", i > 0 ? "," : "");
  print_escape_string(key);
  printf("\":");

  if (0 != (raw = toml_raw_in(curtab, key))) {
    print_raw(raw);
  } else if (0 != (arr = toml_array_in(curtab, key))) {
    print_array(arr);
  } else if (0 != (tab = toml_table_in(curtab, key))) {
    print_table(tab);
  } else {
    abort();
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L23885):**

  ```lm2
  document\config\tomlc99\toml_raw_in(input_tab input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1897)

  Source: [toml.h:166](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L166) · [toml_json.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_84c69666f59c6af0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_raw_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L166)

- [`document\config\toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L23939)

  Raw to boolean

  **Upstream usage excerpt:**

  ```c
    print_escape_string(sval);
    printf("\"}");
    free(sval);
  } else if (0 == toml_rtoi(s, &ival)) {
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
    printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
  } else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
    printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
  } else if (0 == toml_rtots(s, &ts)) {
    char millisec[10];
    if (ts.millisec)
      sprintf(millisec, ".%03d", *ts.millisec);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L23939):**

  ```lm2
  document\config\tomlc99\toml_rtob(input_s input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2055)

  Source: [toml.c:2054](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L2054) · [toml.h:169](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_e50847cc2583c521).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtob](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L169)

- [`document\config\toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L23910)

  **Call shape [`toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L23910):**

  ```lm2
  document\config\tomlc99\toml_rtod(input_s input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2205)

  Source: [toml.h:171](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_3b2dc3718998dc4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtod](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L171)

- [`document\config\toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L23926)

  **Upstream usage excerpt:**

  ```c
    free(sval);
  } else if (0 == toml_rtoi(s, &ival)) {
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
    printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
  } else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
    printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
  } else if (0 == toml_rtots(s, &ts)) {
    char millisec[10];
    if (ts.millisec)
      sprintf(millisec, ".%03d", *ts.millisec);
    else
      millisec[0] = 0;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L23926):**

  ```lm2
  document\config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2146)

  Source: [toml.h:172](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L172) · [toml_json.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_8568099e3eb2b62c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtod_ex](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L172)

- [`document\config\toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L23952)

  Raw to integer

  **Upstream usage excerpt:**

  ```c
  if (0 == toml_rtos(s, &sval)) {
    printf("{\"type\":\"string\",\"value\":\"");
    print_escape_string(sval);
    printf("\"}");
    free(sval);
  } else if (0 == toml_rtoi(s, &ival)) {
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
    printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
  } else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
    printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
  } else if (0 == toml_rtots(s, &ts)) {
    char millisec[10];
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L23952):**

  ```lm2
  document\config\tomlc99\toml_rtoi(input_s input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2073)

  Source: [toml.c:2072](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L2072) · [toml.h:170](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_aa4ef7b1d4a1edb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtoi](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L170)

- [`document\config\toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L23964)

  **Upstream usage excerpt:**

  ```c
  int bval;
  double dval;
  toml_timestamp_t ts;
  char dbuf[100];

  if (0 == toml_rtos(s, &sval)) {
    printf("{\"type\":\"string\",\"value\":\"");
    print_escape_string(sval);
    printf("\"}");
    free(sval);
  } else if (0 == toml_rtoi(s, &ival)) {
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L23964):**

  ```lm2
  document\config\tomlc99\toml_rtos(input_s input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2210)

  Source: [toml.h:168](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L168) · [toml_json.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_67f34b1f9c2c77e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtos](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L168)

- [`document\config\toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L23976)

  **Upstream usage excerpt:**

  ```c
    printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
  } else if (0 == toml_rtob(s, &bval)) {
    printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
  } else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
    printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
  } else if (0 == toml_rtots(s, &ts)) {
    char millisec[10];
    if (ts.millisec)
      sprintf(millisec, ".%03d", *ts.millisec);
    else
      millisec[0] = 0;
    if (ts.year && ts.hour) {
      printf("{\"type\":\"%s\",\"value\":\"%04d-%02d-%02dT%02d:%02d:%02d%"
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L23976):**

  ```lm2
  document\config\tomlc99\toml_rtots(input_s input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1966)

  Source: [toml.h:173](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L173) · [toml_json.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_27222b4a885694a1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_rtots](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L173)

- [`document\config\toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L23833)

  ... retrieve values using key.

  **Upstream usage excerpt:**

  ```c
    printf("},\n");
    stacktop--;
    continue;
  }

  d = toml_string_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = ", key);
    print_string(d.u.s);
    printf(",\n");
    free(d.u.s);
    continue;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L23833):**

  ```lm2
  document\config\tomlc99\toml_string_in(input_arr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2323)

  Source: [toml.h:111](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L111) · [toml.h:112](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_0094f31730766ec6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_string_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L112)

- [`document\config\toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L23874)

  **Upstream usage excerpt:**

  ```c

      if (0 != (raw = toml_raw_in(curtab, key))) {
        print_raw(raw);
      } else if (0 != (arr = toml_array_in(curtab, key))) {
        print_array(arr);
      } else if (0 != (tab = toml_table_in(curtab, key))) {
        print_table(tab);
      } else {
        abort();
      }
    }
    printf("}");
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L23874):**

  ```lm2
  document\config\tomlc99\toml_table_in(input_tab input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1915)

  Source: [toml.h:123](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L123) · [toml_json.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_75f98c4e30a945af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L123)

- [`document\config\toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24025)

  Return the key of a table

  **Call shape [`toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24025):**

  ```lm2
  document\config\tomlc99\toml_table_key(input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1952)

  Source: [toml.h:150](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L150) · [toml.h:151](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_1161bfb9f7724054).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_key](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L151)

- [`document\config\toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24035)

  Return the number of arrays in a table

  **Call shape [`toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24035):**

  ```lm2
  document\config\tomlc99\toml_table_narr(input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1948)

  Source: [toml.h:144](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L144) · [toml.h:145](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_68b9cbed05e47c9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_narr](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L145)

- [`document\config\toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24041)

  Return the number of key-values in a table

  **Call shape [`toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24041):**

  ```lm2
  document\config\tomlc99\toml_table_nkval(input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1946)

  Source: [toml.h:141](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L141) · [toml.h:142](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_378a55c6d3ed52a8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_nkval](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L142)

- [`document\config\toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24047)

  Return the number of sub-tables in a table

  **Call shape [`toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24047):**

  ```lm2
  document\config\tomlc99\toml_table_ntab(input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1950)

  Source: [toml.h:147](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L147) · [toml.h:148](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_0eade40fe32480b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_table_ntab](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L148)

- [`document\config\toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L23839)

  **Upstream usage excerpt:**

  ```c
    prindent();
    printf("%s = %f,\n", key, d.u.d);
    continue;
  }

  d = toml_timestamp_in(curtab, key);
  if (d.ok) {
    prindent();
    printf("%s = ", key);
    print_timestamp(d);
    printf(",\n");
    free(d.u.ts);
    continue;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: TOML в stdin либо пользовательском файле.

  **Call shape [`toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L23839):**

  ```lm2
  document\config\tomlc99\toml_timestamp_in(input_arr input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2354)

  Source: [toml.h:118](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L118) · [toml_cat.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_17a10be1d9259004).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_timestamp_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L118)

- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L23700)

  Convert a UCS char to utf8 code, and return it in buf. Return #bytes used in buf to encode the char, or -1 on error.

  **Call shape [`toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L23700):**

  ```lm2
  document\config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-198)

  Source: [toml.c:193](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L193) · [toml.h:157](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_47901208b90c119c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_ucs_to_utf8](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L157)

- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L23686)

  Convert a char in utf8 into UCS, and store it in *ret. Return #bytes consumed or -1 on failure.

  **Call shape [`toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L23686):**

  ```lm2
  document\config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [toml.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-97)

  Source: [toml.c:93](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L93) · [toml.h:156](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_d2ce916e8e035c7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [Repository: tomlc99: toml_utf8_to_ucs](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L156)

- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L22868)

  **Call shape [`yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L22868):**

  ```lm2
  document\config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1363)

  Source: [yaml.h:960](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L960) · [yaml.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L951)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_e8549628be11afe1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_append_mapping_pair](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L960)

- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L22852)

  **Call shape [`yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L22852):**

  ```lm2
  document\config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1335)

  Source: [yaml.h:945](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L945) · [yaml.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L937)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f828f9735d289732).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_append_sequence_item](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L945)

- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23072)

  **Call shape [`yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23072):**

  ```lm2
  document\config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-781)

  Source: [yaml.h:543](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L543) · [yaml.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_e4b0bb01db806874).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L543)

- [`document\config\yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L22934)

  **Call shape [`yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L22934):**

  ```lm2
  document\config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1036)

  Source: [yaml.h:834](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L834) · [yaml.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L818)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2bdee284069d4a92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L834)

- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23162)

  **Call shape [`yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23162):**

  ```lm2
  document\config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-702)

  Source: [yaml.h:524](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L524) · [yaml.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_34a292517f1964a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_document_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L524)

- [`document\config\yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23316)

  **Call shape [`yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23316):**

  ```lm2
  document\config\libyaml\yaml_emitter_close(input_emitter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dumper.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-86)

  Source: [yaml.h:1982](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1982) · [yaml.h:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1976)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1470938906b3d461).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_close](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1982)

- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23025)

  **Upstream usage excerpt:**

  ```c
          done = 1;
      }

      /* Emit the event. */

      if (!yaml_emitter_emit(&emitter, &event))
          goto emitter_error;
  }

  yaml_parser_delete(&parser);
  yaml_emitter_delete(&emitter);

  return 0;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23025):**

  ```lm2
  document\config\libyaml\yaml_emitter_emit(input_emitter input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [emitter.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=en#line-281)

  Source: [yaml.h:1956](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1956) · [example-reformatter.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_db07db0376b5f832).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_emit](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1956)

- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23321)

  **Call shape [`yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23321):**

  ```lm2
  document\config\libyaml\yaml_emitter_flush(input_emitter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [writer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=en#line-32)

  Source: [yaml.h:2010](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L2010) · [yaml.h:2004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L2004)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b31cc29627ac10a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_flush](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L2010)

- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23326)

  **Upstream usage excerpt:**

  ```c
  /* Initialize the parser and emitter objects. */

  if (!yaml_parser_initialize(&parser))
      goto parser_error;

  if (!yaml_emitter_initialize(&emitter))
      goto emitter_error;

  /* Set the parser parameters. */

  yaml_parser_set_input_file(&parser, stdin);

  /* Set the emitter parameters. */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: YAML в stdin, результат в stdout.

  **Call shape [`yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23326):**

  ```lm2
  document\config\libyaml\yaml_emitter_initialize(input_emitter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-355)

  Source: [yaml.h:1824](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1824) · [example-reformatter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_146a6e56f19d81ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1824)

- [`document\config\yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23331)

  **Call shape [`yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23331):**

  ```lm2
  document\config\libyaml\yaml_emitter_open(input_emitter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dumper.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-62)

  Source: [yaml.h:1969](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1969) · [yaml.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1963)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_dfee24bf8ae67038).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_emitter_open](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1969)

- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23349)

  **Call shape [`yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23349):**

  ```lm2
  document\config\libyaml\yaml_mapping_end_event_initialize(input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-969)

  Source: [yaml.h:648](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L648) · [yaml.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_bafafde262dd29cf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_mapping_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L648)

- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23120)

  **Call shape [`yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23120):**

  ```lm2
  document\config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-930)

  Source: [yaml.h:635](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L635) · [yaml.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_eab280842ec8bc29).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_mapping_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L635)

- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23144)

  **Call shape [`yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23144):**

  ```lm2
  document\config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-821)

  Source: [yaml.h:580](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L580) · [yaml.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_9349c36760223bc5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_scalar_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L580)

- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23354)

  **Call shape [`yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23354):**

  ```lm2
  document\config\libyaml\yaml_sequence_end_event_initialize(input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-914)

  Source: [yaml.h:616](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L616) · [yaml.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_88cb000880398ea7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_sequence_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L616)

- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23102)

  **Call shape [`yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23102):**

  ```lm2
  document\config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-875)

  Source: [yaml.h:603](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L603) · [yaml.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d7175f78dfe9b20f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_sequence_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L603)

- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23359)

  **Call shape [`yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23359):**

  ```lm2
  document\config\libyaml\yaml_stream_end_event_initialize(input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-686)

  Source: [yaml.h:502](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L502) · [yaml.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f94ec5d9acb59493).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_stream_end_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L502)

- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23174)

  **Call shape [`yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23174):**

  ```lm2
  document\config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [api.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-669)

  Source: [yaml.h:490](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L490) · [yaml.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_388ac85491bb65b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [Repository: libyaml: yaml_stream_start_event_initialize](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L490)

<a id="example-capi_f17a05b71ce615c8"></a>
### Call template: `document\config\toml_array_nelem`

Count the three elements in values = [1, 2, 3].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\config\tomlc99\const_toml_array_t: arr
        return: int
        run:
            return: document\config\toml_array_nelem(arr)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `arr` | Non-null toml_array_t returned by toml_array_in(root, "values") after successfully parsing values = [1, 2, 3]. |

Conditions of this example:

- Keep the parsed root alive through the call; release it with toml_free after all borrowed arrays are finished.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L60)

Test execution status: `NOT_RUN`.
