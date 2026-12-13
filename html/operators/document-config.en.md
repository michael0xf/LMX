# Configuration formats

Configuration formats — the gb, inih, LibYAML and tomlc99 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\config`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L23139) | Memory, strings, containers, files and system services. |
| LibYAML | [Help](../../docs/core_catalog/bindings/documents_libyaml.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_libyaml.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L23332) | YAML scanning, parsing and emitting with explicit parser/emitter and event lifetimes. |
| tomlc99 | [Help](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_tomlc99.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L24183) | Parse TOML configuration tables and inspect their typed values; parsed arrays borrow their owning TOML table. |
| inih | [Help](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L23208) | INI parsing calls a synchronous handler for parsed entries and reports the first malformed line. |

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

- [`document\config\ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L23159)

  **Call shape [`gb_ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L23159):**

  ```lm2
  document\config\gb\ini_error_string(input_err)
  ```

  **Implementation in header:** [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:23154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23154)

  Source: [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:23154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23154)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f7a5b65cecd0b080).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:245 (gb: gb_ini_error_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:23154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23154)

- [`document\config\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L23185)

  **Call shape [`gb_ini_parse`](../../docs/core_catalog/bindings/document.lm2#L23185):**

  ```lm2
  document\config\gb\ini_parse(input_filename input_handler_func input_data)
  ```

  **Implementation in header:** [gb_ini.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-333) · [LMX adapter: document.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23176)

  Source: [gb_ini.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-242) · [LMX adapter: document.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23176)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1c8fd6913e4e8f25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:242 (gb: gb_ini_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-242) · [LMX adapter: document.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23176)

- [`document\config\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23199)

  **Call shape [`gb_ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23199):**

  ```lm2
  document\config\gb\ini_parse_file(input_file input_handler_func input_data)
  ```

  **Implementation in header:** [gb_ini.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-347) · [LMX adapter: document.lm2:23190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23190)

  Source: [gb_ini.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-243) · [LMX adapter: document.lm2:23190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23190)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_475832fbac434872).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:243 (gb: gb_ini_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-243) · [LMX adapter: document.lm2:23190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23190)

- [`document\config\inih\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L23248)

  Parse given INI-style file. May have [section]s, name=value pairs (whitespace stripped), and comments starting with ';' (semicolon). Section is "" if name=value pair parsed before any section heading. name:value pairs are also supported as a concession to Python's configparser.

  **Call shape [`ini_parse`](../../docs/core_catalog/bindings/document.lm2#L23248):**

  ```lm2
  document\config\inih\ini_parse(input_filename input_handler input_user)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For each name=value pair parsed, call handler function with given user
  pointer as well as section, name, and value (data only valid for duration
  of handler call). Handler should return nonzero on success, zero on error.

  Returns 0 on success, line number of first error on parse error (doesn't
  stop on first error), -1 on file open error, -2 on memory allocation error
  (only when INI_USE_STACK is zero), or -3 on file read error.

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-280)

  Source: [ini.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-279) · [ini.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-69) · [LMX adapter: document.lm2:23235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23235)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_a7d97347b980a1f3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:82 (inih: ini_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-82) · [LMX adapter: document.lm2:23235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23235)

- [`document\config\inih\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23319)

  Same as ini_parse(), but takes a FILE* instead of filename. This doesn't close the file when it's finished -- the caller must do that.

  **Call shape [`ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23319):**

  ```lm2
  document\config\inih\ini_parse_file(input_file input_handler input_user)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-273)

  Source: [ini.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-272) · [ini.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-84) · [LMX adapter: document.lm2:23307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23307)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_9a260b6f922c351c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:86 (inih: ini_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-86) · [LMX adapter: document.lm2:23307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23307)

- [`document\config\ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L23302)

  Same as ini_parse(), but takes an ini_reader function pointer instead of filename. Used for implementing custom or string-based I/O (see also ini_parse_string).

  **Call shape [`ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L23302):**

  ```lm2
  document\config\inih\ini_parse_stream(input_reader input_stream input_handler input_user)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-95)

  Source: [ini.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-94) · [ini.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-88) · [LMX adapter: document.lm2:23288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23288)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_40fc52218d9c1768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:91 (inih: ini_parse_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-91) · [LMX adapter: document.lm2:23288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23288)

- [`document\config\ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L23264)

  Same as ini_parse(), but takes a zero-terminated string with the INI data instead of a file. Useful for parsing INI data from a network socket or which is already in memory.

  **Call shape [`ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L23264):**

  ```lm2
  document\config\inih\ini_parse_string(input_string input_handler input_user)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-321)

  Source: [ini.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-320) · [ini.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-94) · [LMX adapter: document.lm2:23252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23252)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_1117ef09b39579e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:97 (inih: ini_parse_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-97) · [LMX adapter: document.lm2:23252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23252)

  <a id="scenario-more_data_ini_settings"></a>
  **Read INI settings and locate an invalid line**

  Parse a sensor section containing a name and sample rate. The handler receives section, key and value and copies recognized settings into a structure.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/text_hash_extra_inih.lm2"

  IniSettings:
      return: int
      run:
          InihNative\Settings: settings
          Standard\memset(@settings, 0, sizeof(settings))
          Standard\assert(document\config\ini_parse_string("[sensor]\nname=north\nrate=42\n", InihNative\settingsCallback(), @settings) = 0)
          Standard\assert(settings\rate = 42 && Standard\strcmp(@settings\name[0], "north") = 0 && settings\fields = 2)
          Standard\assert(document\config\ini_parse_string("[sensor]\ninvalid\n", InihNative\settingsCallback(), @settings) = 2)
          Standard\puts("INI sensor north: rate 42; invalid line 2")
          return: 0
  ```

  Check name north, rate 42 and two accepted fields. A second document containing a line without an equals sign reports error line 2.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ini_settings.lm3&lang=en&ref=main#line-1)

- [`document\config\ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L23283)

  Same as ini_parse_string(), but takes a string and its length, avoiding strlen(). Useful for parsing INI data from a network socket or which is already in memory, or interfacing with C++ std::string_view.

  **Call shape [`ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L23283):**

  ```lm2
  document\config\inih\ini_parse_string_length(input_string input_length input_handler input_user)
  ```

  <a id="worked-capi_9e33c6ee265ffd85"></a>
  **LMX example · `ini_parse_string_length`**

  Parse an INI buffer of known length. Send each name and value to the handler and keep the first line number that reports an error.

  ```lm2
  int:
      status := document\config\inih\ini_parse_string_length(source byteCount handler context)
      errorLine := 0
  if: status > 0
      errorLine := status
  ```

  Success returns 0. A positive result identifies a line with an error. A negative result indicates a failure during reading or processing.

  <details>
  <summary>Details from the library documentation</summary>

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-326)

  Source: [ini.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-325) · [ini.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-99) · [LMX adapter: document.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_9e33c6ee265ffd85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:102 (inih: ini_parse_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-102) · [LMX adapter: document.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269)

- [`document\config\toml_parse`](../../docs/core_catalog/bindings/document.lm2#L24251)

  Parse a string containing the full config. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

  **Call shape [`toml_parse`](../../docs/core_catalog/bindings/document.lm2#L24251):**

  ```lm2
  document\config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
  ```

  **C implementation:** [toml.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1402)

  Source: [toml.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-51) · [LMX adapter: document.lm2:24241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24241) · [toml.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-55) · [LMX adapter: document.lm2:24241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24241)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_e9da4580c34079bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:55 (tomlc99: toml_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-55) · [LMX adapter: document.lm2:24241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24241)

- [`document\config\toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L24236)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L24236):**

  ```lm2
  document\config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
  ```

  **C implementation:** [toml.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1480)

  Source: [toml.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-46) · [LMX adapter: document.lm2:24226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24226) · [toml.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-49) · [LMX adapter: document.lm2:24226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24226)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_a7e2c8a4373ace87).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:49 (tomlc99: toml_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-49) · [LMX adapter: document.lm2:24226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24226)

- [`document\config\yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23883)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23883):**

  ```lm2
  document\config\libyaml\yaml_parser_delete(input_parser)
  ```

  **C implementation:** [api.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-220)

  Source: [yaml.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1332) · [LMX adapter: document.lm2:23879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23879) · [example-reformatter.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-106)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_ff77ab45a161a1e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1332 (libyaml: yaml_parser_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1332) · [LMX adapter: document.lm2:23879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23879)

- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23875)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23875):**

  ```lm2
  document\config\libyaml\yaml_parser_initialize(input_parser)
  ```

  **C implementation:** [api.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-177)

  Source: [yaml.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1323) · [LMX adapter: document.lm2:23870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23870) · [example-reformatter.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-68)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_0b9aafe4da5a38ce).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1323 (libyaml: yaml_parser_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1323) · [LMX adapter: document.lm2:23870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23870)

- [`document\config\yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23710)

  **Call shape [`yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23710):**

  ```lm2
  document\config\libyaml\yaml_parser_load(input_parser input_document)
  ```

  **C implementation:** [loader.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=en#line-87)

  Source: [yaml.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1457) · [LMX adapter: document.lm2:23703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23703) · [yaml.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1451) · [LMX adapter: document.lm2:23703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23703)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_123d0afba056685c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1457 (libyaml: yaml_parser_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1457) · [LMX adapter: document.lm2:23703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23703)

  <a id="scenario-more_data_yaml_sequence"></a>
  **Read a YAML sequence**

  Load a YAML sequence containing two scalar values. Sequence items hold node numbers; retrieve each node with yaml_document_get_node.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/documents_libyaml.lm2"

  YamlSequence:
      return: int
      run:
          []char: input := "- red\n- blue\n\0"
          document\config\libyaml\yaml_parser_t: parser
          document\config\libyaml\yaml_document_t: yamlDocument
          Standard\assert(document\config\yaml_parser_initialize(@parser))
          document\config\yaml_parser_set_input_string(@parser, (cast: (const: @uchar) @input[0]), 13)
          Standard\assert(document\config\yaml_parser_load(@parser, @yamlDocument))
          @document\config\libyaml\yaml_node_t: root := document\config\yaml_document_get_root_node(@yamlDocument)
          Standard\assert(root != 0 && root\type = YamlNative\YAML_SEQUENCE_NODE())
          Standard\assert(YamlNative\sequenceLength(root) = 2)
          @document\config\libyaml\yaml_node_t:
              first := document\config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[0])
              second := document\config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[1])
          Standard\assert(first\type = YamlNative\YAML_SCALAR_NODE() && second\type = YamlNative\YAML_SCALAR_NODE())
          Standard\assert(Standard\strcmp((cast: (const: @char) first\data\scalar\value), "red") = 0)
          Standard\assert(Standard\strcmp((cast: (const: @char) second\data\scalar\value), "blue") = 0)
          document\config\yaml_document_delete(@yamlDocument)
          document\config\yaml_parser_delete(@parser)
          Standard\puts("YAML colors: red, blue")
          return: 0
  ```

  Verify two items and the strings red and blue. Delete the document that owns the nodes, then release the parser state.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_yaml_sequence.lm3&lang=en&ref=main#line-1)

- [`document\config\yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23722)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23722):**

  ```lm2
  document\config\libyaml\yaml_parser_parse(input_parser input_event)
  ```

  **C implementation:** [parser.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-189)

  Source: [yaml.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1432) · [LMX adapter: document.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23715) · [example-reformatter.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_3c71e56ca4bb5cc4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1432 (libyaml: yaml_parser_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1432) · [LMX adapter: document.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23715)

- [`document\config\yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23747)

  **Call shape [`yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23747):**

  ```lm2
  document\config\libyaml\yaml_parser_scan(input_parser input_token)
  ```

  **C implementation:** [scanner.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=en#line-749)

  Source: [yaml.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1408) · [LMX adapter: document.lm2:23740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23740) · [yaml.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1401) · [LMX adapter: document.lm2:23740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23740)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1d61867547553cc2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1408 (libyaml: yaml_parser_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1408) · [LMX adapter: document.lm2:23740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23740)

- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23758)

  **Call shape [`yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23758):**

  ```lm2
  document\config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
  ```

  **C implementation:** [api.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-342)

  Source: [yaml.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1384) · [LMX adapter: document.lm2:23752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23752) · [yaml.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1380) · [LMX adapter: document.lm2:23752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23752)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_4fd6a018efd7f0d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1384 (libyaml: yaml_parser_set_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1384) · [LMX adapter: document.lm2:23752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23752)

- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23735)

  **Call shape [`yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23735):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
  ```

  **C implementation:** [api.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-326)

  Source: [yaml.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1373) · [LMX adapter: document.lm2:23727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23727) · [yaml.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1368) · [LMX adapter: document.lm2:23727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23727)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1c3463a2b87c72db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1373 (libyaml: yaml_parser_set_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1373) · [LMX adapter: document.lm2:23727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23727)

- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23698)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23698):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_file(input_parser input_file)
  ```

  **C implementation:** [api.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-309)

  Source: [yaml.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1361) · [LMX adapter: document.lm2:23692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23692) · [example-reformatter.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_4cb66fe9f4078aed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1361 (libyaml: yaml_parser_set_input_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1361) · [LMX adapter: document.lm2:23692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23692)

- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23687)

  **Call shape [`yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23687):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
  ```

  **C implementation:** [api.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-289)

  Source: [yaml.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1347) · [LMX adapter: document.lm2:23679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23679) · [yaml.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1342) · [LMX adapter: document.lm2:23679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23679)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_a8565292d2ff7967).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1347 (libyaml: yaml_parser_set_input_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1347) · [LMX adapter: document.lm2:23679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23679)

<a id="example-capi_1117ef09b39579e4"></a>
### LMX example · `ini_parse_string`

Supply a C string with `[app]` and `[broken` on separate lines. Pass an application context and a handler that accepts all valid entries.

```lm2
ErrorLine:
    const: @char: text
    document\config\inih\ini_handler: handler
    @: context
    return: int
    run:
        return: document\config\inih\ini_parse_string(text handler context)
```

The second header lacks a closing bracket. The parser returns 2, the first erroneous line number.

[`ini_parse_string`](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_1117ef09b39579e4) · [Reference inputs](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L65) · [Call check](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L81)

**Practical examples**

- [Read INI settings and locate an invalid line](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#scenario-more_data_ini_settings)

<a id="purpose-lookup"></a>
## Value lookup and conversion

TOML distinguishes table-key lookup from array-index access. Typed queries check the value representation; key presence and successful conversion are separate checks.

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `document`, `event`, `tab` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `idx`, `key`, `index`, `anchor` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |

- [`document\config\toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L24264)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L24264):**

  ```lm2
  document\config\tomlc99\toml_array_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1956)

  Source: [toml.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-102) · [LMX adapter: document.lm2:24256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24256) · [toml.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-103) · [LMX adapter: document.lm2:24256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24256)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_9210f89c0c483df3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:103 (tomlc99: toml_array_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-103) · [LMX adapter: document.lm2:24256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24256)

- [`document\config\toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L24514)

  For array kind 'v'alue, return the type of values i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0 if unknown

  **Call shape [`toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L24514):**

  ```lm2
  document\config\tomlc99\toml_array_type(input_arr)
  ```

  **C implementation:** [toml.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1930)

  Source: [toml.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-132) · [LMX adapter: document.lm2:24501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501) · [toml.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-136) · [LMX adapter: document.lm2:24501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_637e536d5d965baf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:136 (tomlc99: toml_array_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-136) · [LMX adapter: document.lm2:24501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501)

- [`document\config\toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L24286)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L24286):**

  ```lm2
  document\config\tomlc99\toml_bool_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2272)

  Source: [toml.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-98) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-246)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_b4e770b49faa2f07).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:98 (tomlc99: toml_bool_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-98) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)

- [`document\config\toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L24292)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L24292):**

  ```lm2
  document\config\tomlc99\toml_double_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2286)

  Source: [toml.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-100) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-260)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f21c5d51df147b8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:100 (tomlc99: toml_double_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-100) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)

- [`document\config\toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L24298)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L24298):**

  ```lm2
  document\config\tomlc99\toml_int_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2279)

  Source: [toml.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-99) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_4374b2a1f03ccada).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:99 (tomlc99: toml_int_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-99) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)

- [`document\config\toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L24371)

  ... returns 1 if key exists in tab, 0 otherwise

  **Call shape [`toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L24371):**

  ```lm2
  document\config\tomlc99\toml_key_exists(input_tab input_key)
  ```

  **C implementation:** [toml.c:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1880)

  Source: [toml.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-109) · [LMX adapter: document.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24363) · [toml.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-110) · [LMX adapter: document.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24363)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_59e49fa8ca06d773).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:110 (tomlc99: toml_key_exists)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-110) · [LMX adapter: document.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24363)

- [`document\config\toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L24322)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L24322):**

  ```lm2
  document\config\tomlc99\toml_raw_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1924)

  Source: [toml.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-167) · [LMX adapter: document.lm2:24315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24315) · [toml_json.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-178)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_ac66702396f1ee0a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:167 (tomlc99: toml_raw_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-167) · [LMX adapter: document.lm2:24315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24315)

  <a id="scenario-data_toml_array"></a>
  **Sum an array from TOML**

  Retrieve the weights array and read each value as a 64-bit integer. Use the array size as the loop bound and check every conversion.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlArray:
      return: int
      run:
          []char:
              weightsKey := "weights\0"
              sourceBytes := "weights = [3, 5, 8]\n\0"
          const: @char: source := @sourceBytes[0]
          @char:
              configuration := Standard\malloc(Standard\strlen(source) + 1)
              error := Standard\malloc(200)
          Standard\assert(configuration != 0 && error != 0)
          Standard\strcpy(configuration, source)
          @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
          Standard\assert(root != 0)
          @document\config\tomlc99\toml_array_t: weights := document\config\toml_array_in(root, @weightsKey[0])
          Standard\assert(weights != 0)
          int: count := document\config\toml_array_nelem(weights)
          int64_t:
              total := 0
              value := 0
          int: i := 0
          while: i < count
              Standard\assert(document\config\toml_rtoi(document\config\toml_raw_at(weights, i), @value) = 0)
              total := total + value
              i := i + 1
          Standard\assert(count = 3 && total = 16)
          Standard\assert(count = 3 && total = 16)
          Standard\puts("weights: 3, total: 16")
          document\config\toml_free(root)
          Standard\free(error)
          Standard\free(configuration)
          return: 0
  ```

  The three weights 3, 5 and 8 sum to 16. The array belongs to the TOML tree and is released with its root.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.lm3&lang=en&ref=main#line-1)

- [`document\config\toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L24305)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L24305):**

  ```lm2
  document\config\tomlc99\toml_string_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2265)

  Source: [toml.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-96) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-97) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_01b0211771c2d7b3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:97 (tomlc99: toml_string_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-97) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)

- [`document\config\toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L24275)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L24275):**

  ```lm2
  document\config\tomlc99\toml_table_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1960)

  Source: [toml.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-104) · [LMX adapter: document.lm2:24268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24268) · [toml_json.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_84c3a3ce64cc9632).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:104 (tomlc99: toml_table_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-104) · [LMX adapter: document.lm2:24268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24268)

- [`document\config\toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L24311)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L24311):**

  ```lm2
  document\config\tomlc99\toml_timestamp_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2293)

  Source: [toml.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-101) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279) · [toml_cat.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_c38484a05faf165c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:101 (tomlc99: toml_timestamp_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-101) · [LMX adapter: document.lm2:24279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24279)

- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23591)

  **Call shape [`yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23591):**

  ```lm2
  document\config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
  ```

  **C implementation:** [api.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-797)

  Source: [yaml.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-555) · [LMX adapter: document.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23584) · [yaml.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-549) · [LMX adapter: document.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_aa8772a89603b566).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:555 (libyaml: yaml_alias_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-555) · [LMX adapter: document.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23584)

- [`document\config\yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L23351)

  **Call shape [`yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L23351):**

  ```lm2
  document\config\libyaml\yaml_document_get_node(input_document input_index)
  ```

  **C implementation:** [api.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1165)

  Source: [yaml.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-862) · [LMX adapter: document.lm2:23344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23344) · [yaml.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-855) · [LMX adapter: document.lm2:23344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23344)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_374859ede9aab319).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:862 (libyaml: yaml_document_get_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-862) · [LMX adapter: document.lm2:23344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23344)

- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23796)

  **Call shape [`yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23796):**

  ```lm2
  document\config\libyaml\yaml_document_get_root_node(input_document)
  ```

  **C implementation:** [api.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1180)

  Source: [yaml.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-881) · [LMX adapter: document.lm2:23791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23791) · [yaml.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-875) · [LMX adapter: document.lm2:23791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23791)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_407a4af8de805eae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:881 (libyaml: yaml_document_get_root_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-881) · [LMX adapter: document.lm2:23791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23791)

- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23775)

  **Call shape [`yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23775):**

  ```lm2
  document\config\libyaml\yaml_get_max_nest_level()
  ```

  **C implementation:** [parser.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-172)

  Source: [yaml.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1477) · [LMX adapter: document.lm2:23770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23770)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1a91736824a0826b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1477 (libyaml: yaml_get_max_nest_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1477) · [LMX adapter: document.lm2:23770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23770)

- [`document\config\yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23786)

  **Call shape [`yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23786):**

  ```lm2
  document\config\libyaml\yaml_get_version(input_major input_minor input_patch)
  ```

  **C implementation:** [api.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-19)

  Source: [yaml.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-70) · [LMX adapter: document.lm2:23780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23780) · [yaml.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-64) · [LMX adapter: document.lm2:23780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23780)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_c51473f694120975).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:70 (libyaml: yaml_get_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-70) · [LMX adapter: document.lm2:23780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23780)

- [`document\config\yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23767)

  **Call shape [`yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23767):**

  ```lm2
  document\config\libyaml\yaml_get_version_string()
  ```

  <a id="worked-capi_fe32af449fdb6bfb"></a>
  **LMX example · `yaml_get_version_string`**

  Save the address returned by `yaml_get_version_string` and check it before accessing the data.

  ```lm2
  const: @char: address := document\config\libyaml\yaml_get_version_string()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [api.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-9)

  Source: [yaml.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-59) · [LMX adapter: document.lm2:23762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23762)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_fe32af449fdb6bfb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:59 (libyaml: yaml_get_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-59) · [LMX adapter: document.lm2:23762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23762)

<a id="example-capi_1a91736824a0826b"></a>
### LMX example · `yaml_get_max_nest_level`

Check whether 20 nested YAML levels fit within the parser’s depth limit.

```lm2
DepthWithinLimit:
    return: int
    run:
        int: limit := document\config\libyaml\yaml_get_max_nest_level()
        return: limit >= 20
```

The default limit of 1000 levels leaves ample room. The parser checks the document syntax separately.

[`yaml_get_max_nest_level`](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1a91736824a0826b) · [Reference inputs](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L61)

**Practical examples**

- [Read a YAML sequence](../../docs/core_catalog/bindings/help/documents_libyaml.md#scenario-more_data_yaml_sequence)

<a id="purpose-update"></a>
## Updating and writing

Build a YAML document from scalars, sequences and mappings, then pass it to the emitter. Emitter options control width, indentation and representation; cleanup releases the associated objects.

| Arguments | Meaning and use |
| --- | --- |
| `emitter`, `document`, `event`, `token` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `value`, `length`, `output`, `size`, `size_written`, `file`, `handler`, `data` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `style`, `canonical`, `encoding`, `indent`, `width`, `line_break`, `unicode` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L24192)

  **Call shape [`toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L24192):**

  ```lm2
  document\config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
  ```

  **C implementation:** [toml.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-41)

  Source: [toml.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-158) · [LMX adapter: document.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24186)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_6addb3a4df304d5a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:158 (tomlc99: toml_set_memutil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-158) · [LMX adapter: document.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24186)

- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L23409)

  **Call shape [`yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L23409):**

  ```lm2
  document\config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
  ```

  **C implementation:** [api.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1290)

  Source: [yaml.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-931) · [LMX adapter: document.lm2:23400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23400) · [yaml.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-923) · [LMX adapter: document.lm2:23400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23400)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d208e0a9f6c2cf40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:931 (libyaml: yaml_document_add_mapping)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-931) · [LMX adapter: document.lm2:23400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23400)

- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L23395)

  **Call shape [`yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L23395):**

  ```lm2
  document\config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
  ```

  **C implementation:** [api.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1195)

  Source: [yaml.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-898) · [LMX adapter: document.lm2:23383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23383) · [yaml.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-888) · [LMX adapter: document.lm2:23383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23383)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_75203c21606f8642).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:898 (libyaml: yaml_document_add_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-898) · [LMX adapter: document.lm2:23383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23383)

- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L23423)

  **Call shape [`yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L23423):**

  ```lm2
  document\config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
  ```

  **C implementation:** [api.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1245)

  Source: [yaml.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-915) · [LMX adapter: document.lm2:23414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23414) · [yaml.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-907) · [LMX adapter: document.lm2:23414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23414)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_616ae835c8c7f099).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:915 (libyaml: yaml_document_add_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-915) · [LMX adapter: document.lm2:23414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23414)

- [`document\config\yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23804)

  **Call shape [`yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23804):**

  ```lm2
  document\config\libyaml\yaml_document_delete(input_document)
  ```

  **C implementation:** [api.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1123)

  Source: [yaml.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-847) · [LMX adapter: document.lm2:23800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23800) · [yaml.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-843) · [LMX adapter: document.lm2:23800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23800)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2d3a77310999549b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:847 (libyaml: yaml_document_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-847) · [LMX adapter: document.lm2:23800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23800)

- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23837)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23837):**

  ```lm2
  document\config\libyaml\yaml_emitter_delete(input_emitter)
  ```

  **C implementation:** [api.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-392)

  Source: [yaml.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1833) · [LMX adapter: document.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23833) · [example-reformatter.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_026502298859ccb8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1833 (libyaml: yaml_emitter_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1833) · [LMX adapter: document.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23833)

- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23520)

  **Call shape [`yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23520):**

  ```lm2
  document\config\libyaml\yaml_emitter_dump(input_emitter input_document)
  ```

  **C implementation:** [dumper.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-112)

  Source: [yaml.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1999) · [LMX adapter: document.lm2:23513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23513) · [yaml.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1993) · [LMX adapter: document.lm2:23513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23513)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_519ad1ebd882cc1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1999 (libyaml: yaml_emitter_dump)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1999) · [LMX adapter: document.lm2:23513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23513)

- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23556)

  **Call shape [`yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23556):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
  ```

  **C implementation:** [api.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-572)

  Source: [yaml.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1939) · [LMX adapter: document.lm2:23550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23550) · [yaml.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1934) · [LMX adapter: document.lm2:23550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23550)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_47cd6092b191ed54).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1939 (libyaml: yaml_emitter_set_break)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1939) · [LMX adapter: document.lm2:23550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23550)

- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L23452)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L23452):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
  ```

  **C implementation:** [api.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-524)

  Source: [yaml.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1899) · [LMX adapter: document.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23446) · [example-reformatter.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_0daf0d54090aca0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1899 (libyaml: yaml_emitter_set_canonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1899) · [LMX adapter: document.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23446)

- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23567)

  **Call shape [`yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23567):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
  ```

  **C implementation:** [api.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-511)

  Source: [yaml.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1888) · [LMX adapter: document.lm2:23561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23561) · [yaml.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1883) · [LMX adapter: document.lm2:23561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23561)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2f7502fa4e4616bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1888 (libyaml: yaml_emitter_set_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1888) · [LMX adapter: document.lm2:23561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23561)

- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L23462)

  **Call shape [`yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L23462):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
  ```

  **C implementation:** [api.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-536)

  Source: [yaml.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1909) · [LMX adapter: document.lm2:23456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23456) · [yaml.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1904) · [LMX adapter: document.lm2:23456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23456)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_3ef51ff19062bd6d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1909 (libyaml: yaml_emitter_set_indent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1909) · [LMX adapter: document.lm2:23456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23456)

- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23545)

  **Call shape [`yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23545):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
  ```

  **C implementation:** [api.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-495)

  Source: [yaml.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1877) · [LMX adapter: document.lm2:23537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23537) · [yaml.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1872) · [LMX adapter: document.lm2:23537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23537)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_a3553ff50ea31b1a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1877 (libyaml: yaml_emitter_set_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1877) · [LMX adapter: document.lm2:23537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23537)

- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L23493)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L23493):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
  ```

  **C implementation:** [api.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-478)

  Source: [yaml.h:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1865) · [LMX adapter: document.lm2:23487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23487) · [example-reformatter.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_298c088b0780f441).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1865 (libyaml: yaml_emitter_set_output_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1865) · [LMX adapter: document.lm2:23487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23487)

- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23508)

  **Call shape [`yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23508):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
  ```

  **C implementation:** [api.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-457)

  Source: [yaml.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1851) · [LMX adapter: document.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23498) · [yaml.h:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1843) · [LMX adapter: document.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23498)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b87d3db75bc675f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1851 (libyaml: yaml_emitter_set_output_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1851) · [LMX adapter: document.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23498)

- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L23472)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L23472):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
  ```

  **C implementation:** [api.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-560)

  Source: [yaml.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1929) · [LMX adapter: document.lm2:23466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23466) · [example-reformatter.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-83)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d7e71f1a79311bca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1929 (libyaml: yaml_emitter_set_unicode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1929) · [LMX adapter: document.lm2:23466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23466)

- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L23482)

  **Call shape [`yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L23482):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_width(input_emitter input_width)
  ```

  <a id="worked-capi_f3e7d40768469049"></a>
  **LMX example · `yaml_emitter_set_width`**

  Call `yaml_emitter_set_width` only after a settings change.

  ```lm2
  if: settingsChanged
      document\config\libyaml\yaml_emitter_set_width(emitter width)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [api.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-548)

  Source: [yaml.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1919) · [LMX adapter: document.lm2:23476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23476) · [yaml.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1914) · [LMX adapter: document.lm2:23476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23476)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f3e7d40768469049).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1919 (libyaml: yaml_emitter_set_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1919) · [LMX adapter: document.lm2:23476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23476)

- [`document\config\yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23865)

  **Call shape [`yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23865):**

  ```lm2
  document\config\libyaml\yaml_event_delete(input_event)
  ```

  **C implementation:** [api.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-985)

  Source: [yaml.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-657) · [LMX adapter: document.lm2:23861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23861) · [yaml.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-653) · [LMX adapter: document.lm2:23861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23861)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_5adb1a7fb7cbbba3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:657 (libyaml: yaml_event_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-657) · [LMX adapter: document.lm2:23861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23861)

- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23339)

  **Call shape [`yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23339):**

  ```lm2
  document\config\libyaml\yaml_set_max_nest_level(input_max)
  ```

  **C implementation:** [parser.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-179)

  Source: [yaml.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1491) · [LMX adapter: document.lm2:23335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23335) · [yaml.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1487) · [LMX adapter: document.lm2:23335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23335)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b61e8c0853d4a3dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1491 (libyaml: yaml_set_max_nest_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1491) · [LMX adapter: document.lm2:23335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23335)

- [`document\config\yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23892)

  **Call shape [`yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23892):**

  ```lm2
  document\config\libyaml\yaml_token_delete(input_token)
  ```

  **C implementation:** [api.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-584)

  Source: [yaml.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-345) · [LMX adapter: document.lm2:23888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23888) · [yaml.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-341) · [LMX adapter: document.lm2:23888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23888)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_41d5ade9f8a89567).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:345 (libyaml: yaml_token_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-345) · [LMX adapter: document.lm2:23888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23888)

<a id="purpose-structure"></a>
## Objects, arrays and resources

Traverse TOML tables and arrays within their parsed document. YAML sequence items and mapping pairs connect nodes; deleting the document releases those nodes.

| Arguments | Meaning and use |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |
| `value`, `length` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L24383)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L24383):**

  ```lm2
  document\config\tomlc99\toml_array_in(input_tab input_key)
  ```

  **C implementation:** [toml.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1906)

  Source: [toml.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-120) · [LMX adapter: document.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24375) · [toml.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-121) · [LMX adapter: document.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24375)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_77e21fd890345d6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:121 (tomlc99: toml_array_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-121) · [LMX adapter: document.lm2:24375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24375)

- [`document\config\toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24524)

  Return the key of an array

  **Call shape [`toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24524):**

  ```lm2
  document\config\tomlc99\toml_array_key(input_arr)
  ```

  <a id="worked-capi_9f74ed88731bde31"></a>
  **LMX example · `toml_array_key`**

  Save the address returned by `toml_array_key` and check it before accessing the data.

  ```lm2
  const: @char: address := document\config\tomlc99\toml_array_key(arr)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [toml.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1942)

  Source: [toml.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-138) · [LMX adapter: document.lm2:24518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24518) · [toml.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-139) · [LMX adapter: document.lm2:24518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24518)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_9f74ed88731bde31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:139 (tomlc99: toml_array_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-139) · [LMX adapter: document.lm2:24518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24518)

- [`document\config\toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L24507)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L24507):**

  ```lm2
  document\config\tomlc99\toml_array_kind(input_arr)
  ```

  **C implementation:** [toml.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1928)

  Source: [toml.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-129) · [LMX adapter: document.lm2:24501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501) · [toml.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-130) · [LMX adapter: document.lm2:24501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_6bac848a8e56de2f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:130 (tomlc99: toml_array_kind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-130) · [LMX adapter: document.lm2:24501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24501)

- [`document\config\toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24534)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24534):**

  ```lm2
  document\config\tomlc99\toml_array_nelem(input_arr)
  ```

  **C implementation:** [toml.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1940)

  Source: [toml.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-94) · [LMX adapter: document.lm2:24528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24528) · [toml.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-95) · [LMX adapter: document.lm2:24528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24528)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f17a05b71ce615c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:95 (tomlc99: toml_array_nelem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-95) · [LMX adapter: document.lm2:24528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24528)

- [`document\config\toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L24334)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L24334):**

  ```lm2
  document\config\tomlc99\toml_bool_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2333)

  Source: [toml.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-114) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-170)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_ea0cd8ac819a0185).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:114 (tomlc99: toml_bool_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-114) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)

- [`document\config\toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L24340)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L24340):**

  ```lm2
  document\config\tomlc99\toml_double_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2347)

  Source: [toml.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-116) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_730875c89f027077).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:116 (tomlc99: toml_double_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-116) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)

- [`document\config\toml_free`](../../docs/core_catalog/bindings/document.lm2#L24578)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_free`](../../docs/core_catalog/bindings/document.lm2#L24578):**

  ```lm2
  document\config\tomlc99\toml_free(input_tab)
  ```

  **C implementation:** [toml.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1583)

  Source: [toml.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-58) · [LMX adapter: document.lm2:24572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24572) · [toml.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-62) · [LMX adapter: document.lm2:24572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24572)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_7a6fd6cc0cb8d1f7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:62 (tomlc99: toml_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-62) · [LMX adapter: document.lm2:24572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24572)

- [`document\config\toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L24346)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L24346):**

  ```lm2
  document\config\tomlc99\toml_int_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2340)

  Source: [toml.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-115) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-177)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_bb64740d2b42fc09).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:115 (tomlc99: toml_int_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-115) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)

- [`document\config\toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L24418)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L24418):**

  ```lm2
  document\config\tomlc99\toml_key_in(input_tab input_keyidx)
  ```

  **C implementation:** [toml.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1865)

  Source: [toml.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-107) · [LMX adapter: document.lm2:24410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24410) · [toml.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-108) · [LMX adapter: document.lm2:24410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24410)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_013ef6d12a9986db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:108 (tomlc99: toml_key_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-108) · [LMX adapter: document.lm2:24410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24410)

- [`document\config\toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L24405)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L24405):**

  ```lm2
  document\config\tomlc99\toml_raw_in(input_tab input_key)
  ```

  **C implementation:** [toml.c:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1897)

  Source: [toml.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-166) · [LMX adapter: document.lm2:24398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24398) · [toml_json.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_84c69666f59c6af0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:166 (tomlc99: toml_raw_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-166) · [LMX adapter: document.lm2:24398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24398)

- [`document\config\toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L24459)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L24459):**

  ```lm2
  document\config\tomlc99\toml_rtob(input_s input_ret)
  ```

  **C implementation:** [toml.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2055)

  Source: [toml.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2054) · [toml.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-169) · [LMX adapter: document.lm2:24451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24451)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_e50847cc2583c521).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:169 (tomlc99: toml_rtob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-169) · [LMX adapter: document.lm2:24451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24451)

- [`document\config\toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L24430)

  **Call shape [`toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L24430):**

  ```lm2
  document\config\tomlc99\toml_rtod(input_s input_ret)
  ```

  **C implementation:** [toml.c:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2205)

  Source: [toml.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-171) · [LMX adapter: document.lm2:24423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24423)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_3b2dc3718998dc4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:171 (tomlc99: toml_rtod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-171) · [LMX adapter: document.lm2:24423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24423)

- [`document\config\toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L24446)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L24446):**

  ```lm2
  document\config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
  ```

  **C implementation:** [toml.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2146)

  Source: [toml.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-172) · [LMX adapter: document.lm2:24435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435) · [toml_json.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_8568099e3eb2b62c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:172 (tomlc99: toml_rtod_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-172) · [LMX adapter: document.lm2:24435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435)

- [`document\config\toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L24472)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L24472):**

  ```lm2
  document\config\tomlc99\toml_rtoi(input_s input_ret)
  ```

  **C implementation:** [toml.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2073)

  Source: [toml.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2072) · [toml.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-170) · [LMX adapter: document.lm2:24464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24464)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_aa4ef7b1d4a1edb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:170 (tomlc99: toml_rtoi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-170) · [LMX adapter: document.lm2:24464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24464)

- [`document\config\toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L24484)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L24484):**

  ```lm2
  document\config\tomlc99\toml_rtos(input_s input_ret)
  ```

  **C implementation:** [toml.c:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2210)

  Source: [toml.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-168) · [LMX adapter: document.lm2:24477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24477) · [toml_json.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_67f34b1f9c2c77e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:168 (tomlc99: toml_rtos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-168) · [LMX adapter: document.lm2:24477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24477)

  <a id="scenario-data_toml_owned_string"></a>
  **Extract an owned string from TOML**

  Convert a TOML string containing the escape \n into a string with an actual newline. toml_rtos allocates an independent buffer that can outlive the configuration tree.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlOwnedString:
      return: int
      run:
          []char:
              titleKey := "title\0"
              sourceBytes := "title = \"Line\\nTwo\"\n\0"
          const: @char: source := @sourceBytes[0]
          @char:
              configuration := Standard\malloc(Standard\strlen(source) + 1)
              error := Standard\malloc(200)
              title := 0
          Standard\assert(configuration != 0 && error != 0)
          Standard\strcpy(configuration, source)
          @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
          Standard\assert(root != 0)
          Standard\assert(document\config\toml_rtos(document\config\toml_raw_in(root, @titleKey[0]), @title) = 0)
          Standard\assert(title != 0)
          document\config\toml_free(root)
          Standard\free(error)
          Standard\free(configuration)
          Standard\assert(Standard\strcmp(title, "Line\nTwo") = 0)
          Standard\assert(Standard\strlen(title) = 8)
          Standard\puts("title bytes: 8")
          Standard\free(title)
          return: 0
  ```

  After freeing the tree, the value still contains Line, a newline and Two: eight bytes in total. Free its own buffer last.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.lm3&lang=en&ref=main#line-1)

- [`document\config\toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L24496)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L24496):**

  ```lm2
  document\config\tomlc99\toml_rtots(input_s input_ret)
  ```

  **C implementation:** [toml.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1966)

  Source: [toml.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-173) · [LMX adapter: document.lm2:24489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24489) · [toml_json.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-87)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_27222b4a885694a1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:173 (tomlc99: toml_rtots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-173) · [LMX adapter: document.lm2:24489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24489)

- [`document\config\toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L24353)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L24353):**

  ```lm2
  document\config\tomlc99\toml_string_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2323)

  Source: [toml.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-111) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-112) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_0094f31730766ec6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:112 (tomlc99: toml_string_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-112) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)

- [`document\config\toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L24394)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L24394):**

  ```lm2
  document\config\tomlc99\toml_table_in(input_tab input_key)
  ```

  **C implementation:** [toml.c:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1915)

  Source: [toml.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-123) · [LMX adapter: document.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24387) · [toml_json.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-131)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_75f98c4e30a945af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:123 (tomlc99: toml_table_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-123) · [LMX adapter: document.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24387)

  <a id="scenario-data_toml_server"></a>
  **Read a nested TOML configuration table**

  Parse the server section and convert its fields to an integer and a boolean. Checking each conversion distinguishes a valid value from a missing field or an incompatible type.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlServer:
      return: int
      run:
          []char:
              sectionName := "server\0"
              portKey := "port\0"
              enabledKey := "enabled\0"
              sourceBytes := "[server]\nport = 8080\nenabled = true\n\0"
          const: @char: source := @sourceBytes[0]
          @char:
              configuration := Standard\malloc(Standard\strlen(source) + 1)
              error := Standard\malloc(200)
          Standard\assert(configuration != 0 && error != 0)
          Standard\strcpy(configuration, source)
          @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
          Standard\assert(root != 0)
          @document\config\tomlc99\toml_table_t: server := document\config\toml_table_in(root, @sectionName[0])
          Standard\assert(server != 0)
          int64_t: port := 0
          int: enabled := 0
          Standard\assert(document\config\toml_rtoi(document\config\toml_raw_in(server, @portKey[0]), @port) = 0)
          Standard\assert(document\config\toml_rtob(document\config\toml_raw_in(server, @enabledKey[0]), @enabled) = 0)
          Standard\assert(port = 8080 && enabled = 1)
          Standard\assert(port = 8080 && enabled = 1)
          Standard\puts("server port: 8080, enabled: 1")
          document\config\toml_free(root)
          Standard\free(error)
          Standard\free(configuration)
          return: 0
  ```

  The port is 8080 and enabled is true. Release the configuration tree and its working buffers after reading the settings.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.lm3&lang=en&ref=main#line-1)

- [`document\config\toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24545)

  Return the key of a table

  **Call shape [`toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24545):**

  ```lm2
  document\config\tomlc99\toml_table_key(input_tab)
  ```

  **C implementation:** [toml.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1952)

  Source: [toml.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-150) · [LMX adapter: document.lm2:24539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24539) · [toml.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-151) · [LMX adapter: document.lm2:24539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24539)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_1161bfb9f7724054).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:151 (tomlc99: toml_table_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-151) · [LMX adapter: document.lm2:24539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24539)

- [`document\config\toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24555)

  Return the number of arrays in a table

  **Call shape [`toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24555):**

  ```lm2
  document\config\tomlc99\toml_table_narr(input_tab)
  ```

  **C implementation:** [toml.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1948)

  Source: [toml.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-144) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549) · [toml.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-145) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_68b9cbed05e47c9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:145 (tomlc99: toml_table_narr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-145) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

- [`document\config\toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24561)

  Return the number of key-values in a table

  **Call shape [`toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24561):**

  ```lm2
  document\config\tomlc99\toml_table_nkval(input_tab)
  ```

  **C implementation:** [toml.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1946)

  Source: [toml.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-141) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549) · [toml.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-142) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_378a55c6d3ed52a8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:142 (tomlc99: toml_table_nkval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-142) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

- [`document\config\toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24567)

  Return the number of sub-tables in a table

  **Call shape [`toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24567):**

  ```lm2
  document\config\tomlc99\toml_table_ntab(input_tab)
  ```

  **C implementation:** [toml.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1950)

  Source: [toml.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-147) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549) · [toml.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-148) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_0eade40fe32480b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:148 (tomlc99: toml_table_ntab)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-148) · [LMX adapter: document.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24549)

- [`document\config\toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L24359)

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

  Supply TOML on standard input or name an input file. Example license — MIT.

  **Call shape [`toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L24359):**

  ```lm2
  document\config\tomlc99\toml_timestamp_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2354)

  Source: [toml.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-118) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327) · [toml_cat.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-191)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_17a10be1d9259004).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:118 (tomlc99: toml_timestamp_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-118) · [LMX adapter: document.lm2:24327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24327)

- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L24221)

  Convert a UCS char to utf8 code, and return it in buf. Return #bytes used in buf to encode the char, or -1 on error.

  **Call shape [`toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L24221):**

  ```lm2
  document\config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
  ```

  **C implementation:** [toml.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-198)

  Source: [toml.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-193) · [toml.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-157) · [LMX adapter: document.lm2:24212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24212)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_47901208b90c119c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:157 (tomlc99: toml_ucs_to_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-157) · [LMX adapter: document.lm2:24212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24212)

- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L24207)

  Convert a char in utf8 into UCS, and store it in *ret. Return #bytes consumed or -1 on failure.

  **Call shape [`toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L24207):**

  ```lm2
  document\config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
  ```

  **C implementation:** [toml.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-97)

  Source: [toml.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-93) · [toml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-156) · [LMX adapter: document.lm2:24197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24197)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_d2ce916e8e035c7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:156 (tomlc99: toml_utf8_to_ucs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-156) · [LMX adapter: document.lm2:24197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24197)

- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L23378)

  **Call shape [`yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L23378):**

  ```lm2
  document\config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
  ```

  **C implementation:** [api.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1363)

  Source: [yaml.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-960) · [LMX adapter: document.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23369) · [yaml.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-951) · [LMX adapter: document.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23369)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_e8549628be11afe1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:960 (libyaml: yaml_document_append_mapping_pair)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-960) · [LMX adapter: document.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23369)

- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L23364)

  **Call shape [`yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L23364):**

  ```lm2
  document\config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
  ```

  **C implementation:** [api.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1335)

  Source: [yaml.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-945) · [LMX adapter: document.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23356) · [yaml.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-937) · [LMX adapter: document.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23356)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f828f9735d289732).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:945 (libyaml: yaml_document_append_sequence_item)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-945) · [LMX adapter: document.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23356)

- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23579)

  **Call shape [`yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23579):**

  ```lm2
  document\config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
  ```

  **C implementation:** [api.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-781)

  Source: [yaml.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-543) · [LMX adapter: document.lm2:23572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23572) · [yaml.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-536) · [LMX adapter: document.lm2:23572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23572)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_e4b0bb01db806874).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:543 (libyaml: yaml_document_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-543) · [LMX adapter: document.lm2:23572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23572)

- [`document\config\yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L23441)

  **Call shape [`yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L23441):**

  ```lm2
  document\config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
  ```

  **C implementation:** [api.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1036)

  Source: [yaml.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-834) · [LMX adapter: document.lm2:23428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23428) · [yaml.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-818) · [LMX adapter: document.lm2:23428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23428)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2bdee284069d4a92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:834 (libyaml: yaml_document_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-834) · [LMX adapter: document.lm2:23428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23428)

- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23662)

  **Call shape [`yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23662):**

  ```lm2
  document\config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
  ```

  **C implementation:** [api.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-702)

  Source: [yaml.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-524) · [LMX adapter: document.lm2:23650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23650) · [yaml.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-510) · [LMX adapter: document.lm2:23650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23650)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_34a292517f1964a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:524 (libyaml: yaml_document_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-524) · [LMX adapter: document.lm2:23650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23650)

- [`document\config\yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23814)

  **Call shape [`yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23814):**

  ```lm2
  document\config\libyaml\yaml_emitter_close(input_emitter)
  ```

  **C implementation:** [dumper.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-86)

  Source: [yaml.h:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1982) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809) · [yaml.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1976) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1470938906b3d461).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1982 (libyaml: yaml_emitter_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1982) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809)

- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23532)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23532):**

  ```lm2
  document\config\libyaml\yaml_emitter_emit(input_emitter input_event)
  ```

  **C implementation:** [emitter.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=en#line-281)

  Source: [yaml.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1956) · [LMX adapter: document.lm2:23525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23525) · [example-reformatter.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_db07db0376b5f832).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1956 (libyaml: yaml_emitter_emit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1956) · [LMX adapter: document.lm2:23525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23525)

- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23819)

  **Call shape [`yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23819):**

  ```lm2
  document\config\libyaml\yaml_emitter_flush(input_emitter)
  ```

  **C implementation:** [writer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=en#line-32)

  Source: [yaml.h:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2010) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809) · [yaml.h:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2004) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b31cc29627ac10a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:2010 (libyaml: yaml_emitter_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2010) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809)

- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23824)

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

  Read YAML from standard input and send the result to standard output. Example license — MIT.

  **Call shape [`yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23824):**

  ```lm2
  document\config\libyaml\yaml_emitter_initialize(input_emitter)
  ```

  **C implementation:** [api.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-355)

  Source: [yaml.h:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1824) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809) · [example-reformatter.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_146a6e56f19d81ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1824 (libyaml: yaml_emitter_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1824) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809)

- [`document\config\yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23829)

  **Call shape [`yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23829):**

  ```lm2
  document\config\libyaml\yaml_emitter_open(input_emitter)
  ```

  **C implementation:** [dumper.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-62)

  Source: [yaml.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1969) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809) · [yaml.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1963) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_dfee24bf8ae67038).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1969 (libyaml: yaml_emitter_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1969) · [LMX adapter: document.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23809)

- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23847)

  **Call shape [`yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23847):**

  ```lm2
  document\config\libyaml\yaml_mapping_end_event_initialize(input_event)
  ```

  **C implementation:** [api.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-969)

  Source: [yaml.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-648) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842) · [yaml.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-642) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_bafafde262dd29cf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:648 (libyaml: yaml_mapping_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-648) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842)

- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23625)

  **Call shape [`yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23625):**

  ```lm2
  document\config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  **C implementation:** [api.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-930)

  Source: [yaml.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-635) · [LMX adapter: document.lm2:23613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23613) · [yaml.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-626) · [LMX adapter: document.lm2:23613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23613)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_eab280842ec8bc29).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:635 (libyaml: yaml_mapping_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-635) · [LMX adapter: document.lm2:23613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23613)

- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23645)

  **Call shape [`yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23645):**

  ```lm2
  document\config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
  ```

  **C implementation:** [api.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-821)

  Source: [yaml.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-580) · [LMX adapter: document.lm2:23630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23630) · [yaml.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-566) · [LMX adapter: document.lm2:23630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23630)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_9349c36760223bc5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:580 (libyaml: yaml_scalar_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-580) · [LMX adapter: document.lm2:23630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23630)

- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23852)

  **Call shape [`yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23852):**

  ```lm2
  document\config\libyaml\yaml_sequence_end_event_initialize(input_event)
  ```

  **C implementation:** [api.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-914)

  Source: [yaml.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-616) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842) · [yaml.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-610) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_88cb000880398ea7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:616 (libyaml: yaml_sequence_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-616) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842)

- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23608)

  **Call shape [`yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23608):**

  ```lm2
  document\config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  **C implementation:** [api.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-875)

  Source: [yaml.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-603) · [LMX adapter: document.lm2:23596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23596) · [yaml.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-594) · [LMX adapter: document.lm2:23596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23596)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d7175f78dfe9b20f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:603 (libyaml: yaml_sequence_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-603) · [LMX adapter: document.lm2:23596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23596)

- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23857)

  **Call shape [`yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23857):**

  ```lm2
  document\config\libyaml\yaml_stream_end_event_initialize(input_event)
  ```

  **C implementation:** [api.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-686)

  Source: [yaml.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-502) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842) · [yaml.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-496) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f94ec5d9acb59493).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:502 (libyaml: yaml_stream_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-502) · [LMX adapter: document.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23842)

- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23674)

  **Call shape [`yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23674):**

  ```lm2
  document\config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
  ```

  **C implementation:** [api.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-669)

  Source: [yaml.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-490) · [LMX adapter: document.lm2:23667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23667) · [yaml.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-484) · [LMX adapter: document.lm2:23667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23667)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_388ac85491bb65b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:490 (libyaml: yaml_stream_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-490) · [LMX adapter: document.lm2:23667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23667)

<a id="example-capi_f17a05b71ce615c8"></a>
### LMX example · `toml_array_nelem`

Read the TOML entry `values = [1, 2, 3]`. Obtain the array with `toml_array_in` and keep the root table alive.

```lm2
ValuesCount:
    const: @document\config\tomlc99\toml_array_t: values
    return: int
    run:
        return: document\config\tomlc99\toml_array_nelem(values)
```

The length is 3, so indices 0, 1 and 2 are available. Release the table with `toml_free` after using the array.

[`toml_array_nelem`](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f17a05b71ce615c8) · [Reference inputs](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L67)

**Practical examples**

- [Sum an array from TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.md#scenario-data_toml_array)
- [Extract an owned string from TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.md#scenario-data_toml_owned_string)
- [Read a nested TOML configuration table](../../docs/core_catalog/bindings/help/documents_tomlc99.md#scenario-data_toml_server)
