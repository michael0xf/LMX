# Configuration formats

Configuration formats — the gb, inih, LibYAML and tomlc99 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\config`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22778) | Memory, strings, containers, files and system services. |
| LibYAML | [Help](../../docs/core_catalog/bindings/documents_libyaml.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_libyaml.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22963) | YAML scanning, parsing and emitting with explicit parser/emitter and event lifetimes. |
| tomlc99 | [Help](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2) · [Example](../../docs/core_catalog/bindings/help/documents_tomlc99.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L23796) | Parse TOML configuration tables and inspect their typed values; parsed arrays borrow their owning TOML table. |
| inih | [Help](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22843) | INI parsing calls a synchronous handler for parsed entries and reports the first malformed line. |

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

- [`document\config\ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L22796)

  **Call shape [`gb_ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L22796):**

  ```lm2
  document\config\gb\ini_error_string(input_err)
  ```

  **Implementation in header:** [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22791)

  Source: [gb_ini.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22791)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f7a5b65cecd0b080).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:245 (gb: gb_ini_error_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22791)

- [`document\config\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22820)

  **Call shape [`gb_ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22820):**

  ```lm2
  document\config\gb\ini_parse(input_filename input_handler_func input_data)
  ```

  **Implementation in header:** [gb_ini.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-333) · [LMX adapter: document.lm2:22811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22811)

  Source: [gb_ini.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-242) · [LMX adapter: document.lm2:22811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22811)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1c8fd6913e4e8f25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:242 (gb: gb_ini_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-242) · [LMX adapter: document.lm2:22811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22811)

- [`document\config\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22834)

  **Call shape [`gb_ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22834):**

  ```lm2
  document\config\gb\ini_parse_file(input_file input_handler_func input_data)
  ```

  **Implementation in header:** [gb_ini.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-347) · [LMX adapter: document.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22825)

  Source: [gb_ini.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-243) · [LMX adapter: document.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22825)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_475832fbac434872).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:243 (gb: gb_ini_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-243) · [LMX adapter: document.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22825)

- [`document\config\inih\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22879)

  Parse given INI-style file. May have [section]s, name=value pairs (whitespace stripped), and comments starting with ';' (semicolon). Section is "" if name=value pair parsed before any section heading. name:value pairs are also supported as a concession to Python's configparser.

  **Call shape [`ini_parse`](../../docs/core_catalog/bindings/document.lm2#L22879):**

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

  Source: [ini.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-279) · [ini.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-69) · [LMX adapter: document.lm2:22866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22866)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_a7d97347b980a1f3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:82 (inih: ini_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-82) · [LMX adapter: document.lm2:22866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22866)

- [`document\config\inih\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22950)

  Same as ini_parse(), but takes a FILE* instead of filename. This doesn't close the file when it's finished -- the caller must do that.

  **Call shape [`ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22950):**

  ```lm2
  document\config\inih\ini_parse_file(input_file input_handler input_user)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-273)

  Source: [ini.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-272) · [ini.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-84) · [LMX adapter: document.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22938)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_9a260b6f922c351c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:86 (inih: ini_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-86) · [LMX adapter: document.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22938)

- [`document\config\ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L22933)

  Same as ini_parse(), but takes an ini_reader function pointer instead of filename. Used for implementing custom or string-based I/O (see also ini_parse_string).

  **Call shape [`ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L22933):**

  ```lm2
  document\config\inih\ini_parse_stream(input_reader input_stream input_handler input_user)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-95)

  Source: [ini.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-94) · [ini.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-88) · [LMX adapter: document.lm2:22919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22919)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_40fc52218d9c1768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:91 (inih: ini_parse_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-91) · [LMX adapter: document.lm2:22919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22919)

- [`document\config\ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L22895)

  Same as ini_parse(), but takes a zero-terminated string with the INI data instead of a file. Useful for parsing INI data from a network socket or which is already in memory.

  **Call shape [`ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L22895):**

  ```lm2
  document\config\inih\ini_parse_string(input_string input_handler input_user)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-321)

  Source: [ini.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-320) · [ini.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-94) · [LMX adapter: document.lm2:22883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22883)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_1117ef09b39579e4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:97 (inih: ini_parse_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-97) · [LMX adapter: document.lm2:22883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22883)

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

- [`document\config\ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L22914)

  Same as ini_parse_string(), but takes a string and its length, avoiding strlen(). Useful for parsing INI data from a network socket or which is already in memory, or interfacing with C++ std::string_view.

  **Call shape [`ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L22914):**

  ```lm2
  document\config\inih\ini_parse_string_length(input_string input_length input_handler input_user)
  ```

  <a id="worked-capi_9e33c6ee265ffd85"></a>
  **LMX example · `ini_parse_string_length`**

  Parse an INI buffer of known length. Send each name and value to the handler and keep the first line number that reports an error.

  ```lm2
  int: status := document\config\inih\ini_parse_string_length(source byteCount handler context)
  int: errorLine := 0
  if: status > 0
      errorLine := status
  ```

  Success returns 0. A positive result identifies a line with an error. A negative result indicates a failure during reading or processing.

  <details>
  <summary>Details from the library documentation</summary>

  See documentation in header file.

  </details>

  **C implementation:** [ini.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-326)

  Source: [ini.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.c&lang=en#line-325) · [ini.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-99) · [LMX adapter: document.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22900)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_9e33c6ee265ffd85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: INI file](https://en.wikipedia.org/wiki/INI_file) · [C source: ini.h:102 (inih: ini_parse_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Finih%2Fini.h&lang=en#line-102) · [LMX adapter: document.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22900)

- [`document\config\toml_parse`](../../docs/core_catalog/bindings/document.lm2#L23865)

  Parse a string containing the full config. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

  **Call shape [`toml_parse`](../../docs/core_catalog/bindings/document.lm2#L23865):**

  ```lm2
  document\config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
  ```

  **C implementation:** [toml.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1402)

  Source: [toml.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-51) · [LMX adapter: document.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23854) · [toml.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-55) · [LMX adapter: document.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23854)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_e9da4580c34079bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:55 (tomlc99: toml_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-55) · [LMX adapter: document.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23854)

- [`document\config\toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23849)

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

  **Call shape [`toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L23849):**

  ```lm2
  document\config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
  ```

  **C implementation:** [toml.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1480)

  Source: [toml.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-46) · [LMX adapter: document.lm2:23839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23839) · [toml.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-49) · [LMX adapter: document.lm2:23839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23839)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_a7e2c8a4373ace87).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:49 (tomlc99: toml_parse_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-49) · [LMX adapter: document.lm2:23839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23839)

- [`document\config\yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23529)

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

  **Call shape [`yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L23529):**

  ```lm2
  document\config\libyaml\yaml_parser_delete(input_parser)
  ```

  **C implementation:** [api.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-220)

  Source: [yaml.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1332) · [LMX adapter: document.lm2:23525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23525) · [example-reformatter.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-106)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_ff77ab45a161a1e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1332 (libyaml: yaml_parser_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1332) · [LMX adapter: document.lm2:23525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23525)

- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23521)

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

  **Call shape [`yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L23521):**

  ```lm2
  document\config\libyaml\yaml_parser_initialize(input_parser)
  ```

  **C implementation:** [api.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-177)

  Source: [yaml.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1323) · [LMX adapter: document.lm2:23516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23516) · [example-reformatter.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-68)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_0b9aafe4da5a38ce).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1323 (libyaml: yaml_parser_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1323) · [LMX adapter: document.lm2:23516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23516)

- [`document\config\yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23354)

  **Call shape [`yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L23354):**

  ```lm2
  document\config\libyaml\yaml_parser_load(input_parser input_document)
  ```

  **C implementation:** [loader.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Floader.c&lang=en#line-87)

  Source: [yaml.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1457) · [LMX adapter: document.lm2:23347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23347) · [yaml.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1451) · [LMX adapter: document.lm2:23347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23347)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_123d0afba056685c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1457 (libyaml: yaml_parser_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1457) · [LMX adapter: document.lm2:23347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23347)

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
          @document\config\libyaml\yaml_node_t: first := document\config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[0])
          @document\config\libyaml\yaml_node_t: second := document\config\yaml_document_get_node(@yamlDocument, root\data\sequence\items\start[1])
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

- [`document\config\yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23366)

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

  **Call shape [`yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L23366):**

  ```lm2
  document\config\libyaml\yaml_parser_parse(input_parser input_event)
  ```

  **C implementation:** [parser.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-189)

  Source: [yaml.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1432) · [LMX adapter: document.lm2:23359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23359) · [example-reformatter.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_3c71e56ca4bb5cc4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1432 (libyaml: yaml_parser_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1432) · [LMX adapter: document.lm2:23359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23359)

- [`document\config\yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23391)

  **Call shape [`yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L23391):**

  ```lm2
  document\config\libyaml\yaml_parser_scan(input_parser input_token)
  ```

  **C implementation:** [scanner.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fscanner.c&lang=en#line-749)

  Source: [yaml.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1408) · [LMX adapter: document.lm2:23384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23384) · [yaml.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1401) · [LMX adapter: document.lm2:23384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23384)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1d61867547553cc2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1408 (libyaml: yaml_parser_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1408) · [LMX adapter: document.lm2:23384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23384)

- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23402)

  **Call shape [`yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23402):**

  ```lm2
  document\config\libyaml\yaml_parser_set_encoding(input_parser input_encoding)
  ```

  **C implementation:** [api.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-342)

  Source: [yaml.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1384) · [LMX adapter: document.lm2:23396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23396) · [yaml.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1380) · [LMX adapter: document.lm2:23396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23396)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_4fd6a018efd7f0d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1384 (libyaml: yaml_parser_set_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1384) · [LMX adapter: document.lm2:23396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23396)

- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23379)

  **Call shape [`yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L23379):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input(input_parser input_handler input_data)
  ```

  **C implementation:** [api.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-326)

  Source: [yaml.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1373) · [LMX adapter: document.lm2:23371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23371) · [yaml.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1368) · [LMX adapter: document.lm2:23371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23371)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1c3463a2b87c72db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1373 (libyaml: yaml_parser_set_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1373) · [LMX adapter: document.lm2:23371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23371)

- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23342)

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

  **Call shape [`yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L23342):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_file(input_parser input_file)
  ```

  **C implementation:** [api.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-309)

  Source: [yaml.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1361) · [LMX adapter: document.lm2:23336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23336) · [example-reformatter.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_4cb66fe9f4078aed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1361 (libyaml: yaml_parser_set_input_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1361) · [LMX adapter: document.lm2:23336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23336)

- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23331)

  **Call shape [`yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L23331):**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_string(input_parser input_input input_size)
  ```

  **C implementation:** [api.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-289)

  Source: [yaml.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1347) · [LMX adapter: document.lm2:23323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23323) · [yaml.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1342) · [LMX adapter: document.lm2:23323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23323)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_a8565292d2ff7967).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1347 (libyaml: yaml_parser_set_input_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1347) · [LMX adapter: document.lm2:23323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23323)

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

[`ini_parse_string`](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_1117ef09b39579e4) · [Reference inputs](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L72)

**Practical examples**

- [Read INI settings and locate an invalid line](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#scenario-more_data_ini_settings)

<a id="purpose-lookup"></a>
## Value lookup and conversion

TOML distinguishes table-key lookup from array-index access. Typed queries check the value representation; key presence and successful conversion are separate checks.

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `document`, `event`, `tab` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `idx`, `key`, `index`, `anchor` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |

- [`document\config\toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L23878)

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

  **Call shape [`toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L23878):**

  ```lm2
  document\config\tomlc99\toml_array_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1956)

  Source: [toml.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-102) · [LMX adapter: document.lm2:23870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23870) · [toml.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-103) · [LMX adapter: document.lm2:23870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23870)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_9210f89c0c483df3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:103 (tomlc99: toml_array_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-103) · [LMX adapter: document.lm2:23870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23870)

- [`document\config\toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L24128)

  For array kind 'v'alue, return the type of values i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0 if unknown

  **Call shape [`toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L24128):**

  ```lm2
  document\config\tomlc99\toml_array_type(input_arr)
  ```

  **C implementation:** [toml.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1930)

  Source: [toml.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-132) · [LMX adapter: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24115) · [toml.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-136) · [LMX adapter: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24115)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_637e536d5d965baf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:136 (tomlc99: toml_array_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-136) · [LMX adapter: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24115)

- [`document\config\toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L23900)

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

  **Call shape [`toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L23900):**

  ```lm2
  document\config\tomlc99\toml_bool_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2272)

  Source: [toml.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-98) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893) · [toml_cat.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-246)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_b4e770b49faa2f07).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:98 (tomlc99: toml_bool_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-98) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893)

- [`document\config\toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L23906)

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

  **Call shape [`toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L23906):**

  ```lm2
  document\config\tomlc99\toml_double_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2286)

  Source: [toml.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-100) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893) · [toml_cat.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-260)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f21c5d51df147b8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:100 (tomlc99: toml_double_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-100) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893)

- [`document\config\toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L23912)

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

  **Call shape [`toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L23912):**

  ```lm2
  document\config\tomlc99\toml_int_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2279)

  Source: [toml.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-99) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893) · [toml_cat.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_4374b2a1f03ccada).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:99 (tomlc99: toml_int_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-99) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893)

- [`document\config\toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L23985)

  ... returns 1 if key exists in tab, 0 otherwise

  **Call shape [`toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L23985):**

  ```lm2
  document\config\tomlc99\toml_key_exists(input_tab input_key)
  ```

  **C implementation:** [toml.c:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1880)

  Source: [toml.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-109) · [LMX adapter: document.lm2:23977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23977) · [toml.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-110) · [LMX adapter: document.lm2:23977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23977)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_59e49fa8ca06d773).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:110 (tomlc99: toml_key_exists)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-110) · [LMX adapter: document.lm2:23977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23977)

- [`document\config\toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L23936)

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

  **Call shape [`toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L23936):**

  ```lm2
  document\config\tomlc99\toml_raw_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1924)

  Source: [toml.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-167) · [LMX adapter: document.lm2:23929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23929) · [toml_json.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-178)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_ac66702396f1ee0a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:167 (tomlc99: toml_raw_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-167) · [LMX adapter: document.lm2:23929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23929)

  <a id="scenario-data_toml_array"></a>
  **Sum an array from TOML**

  Retrieve the weights array and read each value as a 64-bit integer. Use the array size as the loop bound and check every conversion.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlArray:
      return: int
      run:
          []char: weightsKey := "weights\0"
          []char: sourceBytes := "weights = [3, 5, 8]\n\0"
          const: @char: source := @sourceBytes[0]
          @char: configuration := Standard\malloc(Standard\strlen(source) + 1)
          @char: error := Standard\malloc(200)
          Standard\assert(configuration != 0 && error != 0)
          Standard\strcpy(configuration, source)
          @document\config\tomlc99\toml_table_t: root := document\config\toml_parse(configuration, error, 200)
          Standard\assert(root != 0)
          @document\config\tomlc99\toml_array_t: weights := document\config\toml_array_in(root, @weightsKey[0])
          Standard\assert(weights != 0)
          int: count := document\config\toml_array_nelem(weights)
          int64_t: total := 0
          int64_t: value := 0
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

- [`document\config\toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L23919)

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

  **Call shape [`toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L23919):**

  ```lm2
  document\config\tomlc99\toml_string_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2265)

  Source: [toml.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-96) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893) · [toml.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-97) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_01b0211771c2d7b3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:97 (tomlc99: toml_string_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-97) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893)

- [`document\config\toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L23889)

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

  **Call shape [`toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L23889):**

  ```lm2
  document\config\tomlc99\toml_table_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1960)

  Source: [toml.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-104) · [LMX adapter: document.lm2:23882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23882) · [toml_json.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_84c3a3ce64cc9632).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:104 (tomlc99: toml_table_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-104) · [LMX adapter: document.lm2:23882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23882)

- [`document\config\toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L23925)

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

  **Call shape [`toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L23925):**

  ```lm2
  document\config\tomlc99\toml_timestamp_at(input_arr input_idx)
  ```

  **C implementation:** [toml.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2293)

  Source: [toml.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-101) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893) · [toml_cat.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_c38484a05faf165c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:101 (tomlc99: toml_timestamp_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-101) · [LMX adapter: document.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23893)

- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23228)

  **Call shape [`yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23228):**

  ```lm2
  document\config\libyaml\yaml_alias_event_initialize(input_event input_anchor)
  ```

  **C implementation:** [api.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-797)

  Source: [yaml.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-555) · [LMX adapter: document.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23221) · [yaml.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-549) · [LMX adapter: document.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23221)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_aa8772a89603b566).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:555 (libyaml: yaml_alias_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-555) · [LMX adapter: document.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23221)

- [`document\config\yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L22982)

  **Call shape [`yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L22982):**

  ```lm2
  document\config\libyaml\yaml_document_get_node(input_document input_index)
  ```

  **C implementation:** [api.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1165)

  Source: [yaml.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-862) · [LMX adapter: document.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22975) · [yaml.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-855) · [LMX adapter: document.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22975)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_374859ede9aab319).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:862 (libyaml: yaml_document_get_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-862) · [LMX adapter: document.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22975)

- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23442)

  **Call shape [`yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L23442):**

  ```lm2
  document\config\libyaml\yaml_document_get_root_node(input_document)
  ```

  **C implementation:** [api.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1180)

  Source: [yaml.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-881) · [LMX adapter: document.lm2:23437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23437) · [yaml.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-875) · [LMX adapter: document.lm2:23437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23437)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_407a4af8de805eae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:881 (libyaml: yaml_document_get_root_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-881) · [LMX adapter: document.lm2:23437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23437)

- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23419)

  **Call shape [`yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L23419):**

  ```lm2
  document\config\libyaml\yaml_get_max_nest_level()
  ```

  **C implementation:** [parser.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-172)

  Source: [yaml.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1477) · [LMX adapter: document.lm2:23414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23414)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1a91736824a0826b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1477 (libyaml: yaml_get_max_nest_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1477) · [LMX adapter: document.lm2:23414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23414)

- [`document\config\yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23432)

  **Call shape [`yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L23432):**

  ```lm2
  document\config\libyaml\yaml_get_version(input_major input_minor input_patch)
  ```

  **C implementation:** [api.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-19)

  Source: [yaml.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-70) · [LMX adapter: document.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23424) · [yaml.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-64) · [LMX adapter: document.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23424)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_c51473f694120975).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:70 (libyaml: yaml_get_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-70) · [LMX adapter: document.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23424)

- [`document\config\yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23411)

  **Call shape [`yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L23411):**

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

  Source: [yaml.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-59) · [LMX adapter: document.lm2:23406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23406)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_fe32af449fdb6bfb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:59 (libyaml: yaml_get_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-59) · [LMX adapter: document.lm2:23406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23406)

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

[`yaml_get_max_nest_level`](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1a91736824a0826b) · [Reference inputs](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L43) · [Call check](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L55)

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

- [`document\config\toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L23805)

  **Call shape [`toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L23805):**

  ```lm2
  document\config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
  ```

  **C implementation:** [toml.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-41)

  Source: [toml.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-158) · [LMX adapter: document.lm2:23799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23799)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_6addb3a4df304d5a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:158 (tomlc99: toml_set_memutil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-158) · [LMX adapter: document.lm2:23799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23799)

- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L23044)

  **Call shape [`yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L23044):**

  ```lm2
  document\config\libyaml\yaml_document_add_mapping(input_document input_tag input_style)
  ```

  **C implementation:** [api.c:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1290)

  Source: [yaml.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-931) · [LMX adapter: document.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23035) · [yaml.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-923) · [LMX adapter: document.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23035)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d208e0a9f6c2cf40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:931 (libyaml: yaml_document_add_mapping)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-931) · [LMX adapter: document.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23035)

- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L23030)

  **Call shape [`yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L23030):**

  ```lm2
  document\config\libyaml\yaml_document_add_scalar(input_document input_tag input_value input_length input_style)
  ```

  **C implementation:** [api.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1195)

  Source: [yaml.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-898) · [LMX adapter: document.lm2:23017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017) · [yaml.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-888) · [LMX adapter: document.lm2:23017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_75203c21606f8642).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:898 (libyaml: yaml_document_add_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-898) · [LMX adapter: document.lm2:23017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23017)

- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L23058)

  **Call shape [`yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L23058):**

  ```lm2
  document\config\libyaml\yaml_document_add_sequence(input_document input_tag input_style)
  ```

  **C implementation:** [api.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1245)

  Source: [yaml.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-915) · [LMX adapter: document.lm2:23049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23049) · [yaml.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-907) · [LMX adapter: document.lm2:23049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23049)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_616ae835c8c7f099).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:915 (libyaml: yaml_document_add_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-915) · [LMX adapter: document.lm2:23049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23049)

- [`document\config\yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23450)

  **Call shape [`yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L23450):**

  ```lm2
  document\config\libyaml\yaml_document_delete(input_document)
  ```

  **C implementation:** [api.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1123)

  Source: [yaml.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-847) · [LMX adapter: document.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23446) · [yaml.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-843) · [LMX adapter: document.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23446)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2d3a77310999549b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:847 (libyaml: yaml_document_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-847) · [LMX adapter: document.lm2:23446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23446)

- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23483)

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

  **Call shape [`yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L23483):**

  ```lm2
  document\config\libyaml\yaml_emitter_delete(input_emitter)
  ```

  **C implementation:** [api.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-392)

  Source: [yaml.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1833) · [LMX adapter: document.lm2:23479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23479) · [example-reformatter.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_026502298859ccb8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1833 (libyaml: yaml_emitter_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1833) · [LMX adapter: document.lm2:23479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23479)

- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23157)

  **Call shape [`yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L23157):**

  ```lm2
  document\config\libyaml\yaml_emitter_dump(input_emitter input_document)
  ```

  **C implementation:** [dumper.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-112)

  Source: [yaml.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1999) · [LMX adapter: document.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23150) · [yaml.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1993) · [LMX adapter: document.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23150)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_519ad1ebd882cc1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1999 (libyaml: yaml_emitter_dump)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1999) · [LMX adapter: document.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23150)

- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23193)

  **Call shape [`yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L23193):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_break(input_emitter input_line_break)
  ```

  **C implementation:** [api.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-572)

  Source: [yaml.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1939) · [LMX adapter: document.lm2:23187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23187) · [yaml.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1934) · [LMX adapter: document.lm2:23187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23187)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_47cd6092b191ed54).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1939 (libyaml: yaml_emitter_set_break)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1939) · [LMX adapter: document.lm2:23187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23187)

- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L23089)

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

  **Call shape [`yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L23089):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_canonical(input_emitter input_canonical)
  ```

  **C implementation:** [api.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-524)

  Source: [yaml.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1899) · [LMX adapter: document.lm2:23083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23083) · [example-reformatter.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-82)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_0daf0d54090aca0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1899 (libyaml: yaml_emitter_set_canonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1899) · [LMX adapter: document.lm2:23083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23083)

- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23204)

  **Call shape [`yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L23204):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_encoding(input_emitter input_encoding)
  ```

  **C implementation:** [api.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-511)

  Source: [yaml.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1888) · [LMX adapter: document.lm2:23198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23198) · [yaml.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1883) · [LMX adapter: document.lm2:23198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23198)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2f7502fa4e4616bc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1888 (libyaml: yaml_emitter_set_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1888) · [LMX adapter: document.lm2:23198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23198)

- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L23099)

  **Call shape [`yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L23099):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_indent(input_emitter input_indent)
  ```

  **C implementation:** [api.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-536)

  Source: [yaml.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1909) · [LMX adapter: document.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23093) · [yaml.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1904) · [LMX adapter: document.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23093)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_3ef51ff19062bd6d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1909 (libyaml: yaml_emitter_set_indent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1909) · [LMX adapter: document.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23093)

- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23182)

  **Call shape [`yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L23182):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output(input_emitter input_handler input_data)
  ```

  **C implementation:** [api.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-495)

  Source: [yaml.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1877) · [LMX adapter: document.lm2:23174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23174) · [yaml.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1872) · [LMX adapter: document.lm2:23174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23174)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_a3553ff50ea31b1a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1877 (libyaml: yaml_emitter_set_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1877) · [LMX adapter: document.lm2:23174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23174)

- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L23130)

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

  **Call shape [`yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L23130):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_file(input_emitter input_file)
  ```

  **C implementation:** [api.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-478)

  Source: [yaml.h:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1865) · [LMX adapter: document.lm2:23124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23124) · [example-reformatter.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_298c088b0780f441).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1865 (libyaml: yaml_emitter_set_output_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1865) · [LMX adapter: document.lm2:23124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23124)

- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23145)

  **Call shape [`yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L23145):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_string(input_emitter input_output input_size input_size_written)
  ```

  **C implementation:** [api.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-457)

  Source: [yaml.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1851) · [LMX adapter: document.lm2:23135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135) · [yaml.h:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1843) · [LMX adapter: document.lm2:23135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b87d3db75bc675f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1851 (libyaml: yaml_emitter_set_output_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1851) · [LMX adapter: document.lm2:23135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23135)

- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L23109)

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

  **Call shape [`yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L23109):**

  ```lm2
  document\config\libyaml\yaml_emitter_set_unicode(input_emitter input_unicode)
  ```

  **C implementation:** [api.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-560)

  Source: [yaml.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1929) · [LMX adapter: document.lm2:23103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23103) · [example-reformatter.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-83)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d7e71f1a79311bca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1929 (libyaml: yaml_emitter_set_unicode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1929) · [LMX adapter: document.lm2:23103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23103)

- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L23119)

  **Call shape [`yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L23119):**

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

  Source: [yaml.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1919) · [LMX adapter: document.lm2:23113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23113) · [yaml.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1914) · [LMX adapter: document.lm2:23113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23113)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f3e7d40768469049).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1919 (libyaml: yaml_emitter_set_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1919) · [LMX adapter: document.lm2:23113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23113)

- [`document\config\yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23511)

  **Call shape [`yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L23511):**

  ```lm2
  document\config\libyaml\yaml_event_delete(input_event)
  ```

  **C implementation:** [api.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-985)

  Source: [yaml.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-657) · [LMX adapter: document.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23507) · [yaml.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-653) · [LMX adapter: document.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23507)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_5adb1a7fb7cbbba3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:657 (libyaml: yaml_event_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-657) · [LMX adapter: document.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23507)

- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L22970)

  **Call shape [`yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L22970):**

  ```lm2
  document\config\libyaml\yaml_set_max_nest_level(input_max)
  ```

  **C implementation:** [parser.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fparser.c&lang=en#line-179)

  Source: [yaml.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1491) · [LMX adapter: document.lm2:22966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22966) · [yaml.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1487) · [LMX adapter: document.lm2:22966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22966)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b61e8c0853d4a3dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1491 (libyaml: yaml_set_max_nest_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1491) · [LMX adapter: document.lm2:22966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22966)

- [`document\config\yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23538)

  **Call shape [`yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L23538):**

  ```lm2
  document\config\libyaml\yaml_token_delete(input_token)
  ```

  **C implementation:** [api.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-584)

  Source: [yaml.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-345) · [LMX adapter: document.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23534) · [yaml.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-341) · [LMX adapter: document.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23534)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_41d5ade9f8a89567).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:345 (libyaml: yaml_token_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-345) · [LMX adapter: document.lm2:23534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23534)

<a id="purpose-structure"></a>
## Objects, arrays and resources

Traverse TOML tables and arrays within their parsed document. YAML sequence items and mapping pairs connect nodes; deleting the document releases those nodes.

| Arguments | Meaning and use |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |
| `value`, `length` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L23997)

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

  **Call shape [`toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L23997):**

  ```lm2
  document\config\tomlc99\toml_array_in(input_tab input_key)
  ```

  **C implementation:** [toml.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1906)

  Source: [toml.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-120) · [LMX adapter: document.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23989) · [toml.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-121) · [LMX adapter: document.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23989)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_77e21fd890345d6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:121 (tomlc99: toml_array_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-121) · [LMX adapter: document.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23989)

- [`document\config\toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24138)

  Return the key of an array

  **Call shape [`toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L24138):**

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

  Source: [toml.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-138) · [LMX adapter: document.lm2:24132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24132) · [toml.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-139) · [LMX adapter: document.lm2:24132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24132)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_9f74ed88731bde31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:139 (tomlc99: toml_array_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-139) · [LMX adapter: document.lm2:24132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24132)

- [`document\config\toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L24121)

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

  **Call shape [`toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L24121):**

  ```lm2
  document\config\tomlc99\toml_array_kind(input_arr)
  ```

  **C implementation:** [toml.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1928)

  Source: [toml.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-129) · [LMX adapter: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24115) · [toml.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-130) · [LMX adapter: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24115)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_6bac848a8e56de2f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:130 (tomlc99: toml_array_kind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-130) · [LMX adapter: document.lm2:24115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24115)

- [`document\config\toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24148)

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

  **Call shape [`toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L24148):**

  ```lm2
  document\config\tomlc99\toml_array_nelem(input_arr)
  ```

  **C implementation:** [toml.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1940)

  Source: [toml.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-94) · [LMX adapter: document.lm2:24142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24142) · [toml.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-95) · [LMX adapter: document.lm2:24142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24142)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f17a05b71ce615c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:95 (tomlc99: toml_array_nelem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-95) · [LMX adapter: document.lm2:24142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24142)

- [`document\config\toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L23948)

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

  **Call shape [`toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L23948):**

  ```lm2
  document\config\tomlc99\toml_bool_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2333)

  Source: [toml.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-114) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941) · [toml_cat.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-170)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_ea0cd8ac819a0185).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:114 (tomlc99: toml_bool_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-114) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941)

- [`document\config\toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L23954)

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

  **Call shape [`toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L23954):**

  ```lm2
  document\config\tomlc99\toml_double_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2347)

  Source: [toml.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-116) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941) · [toml_cat.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_730875c89f027077).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:116 (tomlc99: toml_double_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-116) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941)

- [`document\config\toml_free`](../../docs/core_catalog/bindings/document.lm2#L24192)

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

  **Call shape [`toml_free`](../../docs/core_catalog/bindings/document.lm2#L24192):**

  ```lm2
  document\config\tomlc99\toml_free(input_tab)
  ```

  **C implementation:** [toml.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1583)

  Source: [toml.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-58) · [LMX adapter: document.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24186) · [toml.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-62) · [LMX adapter: document.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24186)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_7a6fd6cc0cb8d1f7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:62 (tomlc99: toml_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-62) · [LMX adapter: document.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24186)

- [`document\config\toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L23960)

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

  **Call shape [`toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L23960):**

  ```lm2
  document\config\tomlc99\toml_int_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2340)

  Source: [toml.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-115) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941) · [toml_cat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-177)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_bb64740d2b42fc09).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:115 (tomlc99: toml_int_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-115) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941)

- [`document\config\toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L24032)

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

  **Call shape [`toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L24032):**

  ```lm2
  document\config\tomlc99\toml_key_in(input_tab input_keyidx)
  ```

  **C implementation:** [toml.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1865)

  Source: [toml.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-107) · [LMX adapter: document.lm2:24024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24024) · [toml.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-108) · [LMX adapter: document.lm2:24024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24024)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_013ef6d12a9986db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:108 (tomlc99: toml_key_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-108) · [LMX adapter: document.lm2:24024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24024)

- [`document\config\toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L24019)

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

  **Call shape [`toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L24019):**

  ```lm2
  document\config\tomlc99\toml_raw_in(input_tab input_key)
  ```

  **C implementation:** [toml.c:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1897)

  Source: [toml.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-166) · [LMX adapter: document.lm2:24012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24012) · [toml_json.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_84c69666f59c6af0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:166 (tomlc99: toml_raw_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-166) · [LMX adapter: document.lm2:24012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24012)

- [`document\config\toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L24073)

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

  **Call shape [`toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L24073):**

  ```lm2
  document\config\tomlc99\toml_rtob(input_s input_ret)
  ```

  **C implementation:** [toml.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2055)

  Source: [toml.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2054) · [toml.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-169) · [LMX adapter: document.lm2:24065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24065)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_e50847cc2583c521).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:169 (tomlc99: toml_rtob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-169) · [LMX adapter: document.lm2:24065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24065)

- [`document\config\toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L24044)

  **Call shape [`toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L24044):**

  ```lm2
  document\config\tomlc99\toml_rtod(input_s input_ret)
  ```

  **C implementation:** [toml.c:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2205)

  Source: [toml.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-171) · [LMX adapter: document.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24037)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_3b2dc3718998dc4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:171 (tomlc99: toml_rtod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-171) · [LMX adapter: document.lm2:24037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24037)

- [`document\config\toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L24060)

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

  **Call shape [`toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L24060):**

  ```lm2
  document\config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
  ```

  **C implementation:** [toml.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2146)

  Source: [toml.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-172) · [LMX adapter: document.lm2:24049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24049) · [toml_json.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_8568099e3eb2b62c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:172 (tomlc99: toml_rtod_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-172) · [LMX adapter: document.lm2:24049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24049)

- [`document\config\toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L24086)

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

  **Call shape [`toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L24086):**

  ```lm2
  document\config\tomlc99\toml_rtoi(input_s input_ret)
  ```

  **C implementation:** [toml.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2073)

  Source: [toml.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2072) · [toml.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-170) · [LMX adapter: document.lm2:24078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24078)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_aa4ef7b1d4a1edb2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:170 (tomlc99: toml_rtoi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-170) · [LMX adapter: document.lm2:24078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24078)

- [`document\config\toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L24098)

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

  **Call shape [`toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L24098):**

  ```lm2
  document\config\tomlc99\toml_rtos(input_s input_ret)
  ```

  **C implementation:** [toml.c:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2210)

  Source: [toml.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-168) · [LMX adapter: document.lm2:24091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24091) · [toml_json.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_67f34b1f9c2c77e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:168 (tomlc99: toml_rtos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-168) · [LMX adapter: document.lm2:24091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24091)

  <a id="scenario-data_toml_owned_string"></a>
  **Extract an owned string from TOML**

  Convert a TOML string containing the escape \n into a string with an actual newline. toml_rtos allocates an independent buffer that can outlive the configuration tree.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlOwnedString:
      return: int
      run:
          []char: titleKey := "title\0"
          []char: sourceBytes := "title = \"Line\\nTwo\"\n\0"
          const: @char: source := @sourceBytes[0]
          @char: configuration := Standard\malloc(Standard\strlen(source) + 1)
          @char: error := Standard\malloc(200)
          @char: title := 0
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

- [`document\config\toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L24110)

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

  **Call shape [`toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L24110):**

  ```lm2
  document\config\tomlc99\toml_rtots(input_s input_ret)
  ```

  **C implementation:** [toml.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1966)

  Source: [toml.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-173) · [LMX adapter: document.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24103) · [toml_json.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-87)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_27222b4a885694a1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:173 (tomlc99: toml_rtots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-173) · [LMX adapter: document.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24103)

- [`document\config\toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L23967)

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

  **Call shape [`toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L23967):**

  ```lm2
  document\config\tomlc99\toml_string_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2323)

  Source: [toml.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-111) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941) · [toml.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-112) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_0094f31730766ec6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:112 (tomlc99: toml_string_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-112) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941)

- [`document\config\toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L24008)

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

  **Call shape [`toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L24008):**

  ```lm2
  document\config\tomlc99\toml_table_in(input_tab input_key)
  ```

  **C implementation:** [toml.c:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1915)

  Source: [toml.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-123) · [LMX adapter: document.lm2:24001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24001) · [toml_json.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=en#line-131)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_75f98c4e30a945af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:123 (tomlc99: toml_table_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-123) · [LMX adapter: document.lm2:24001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24001)

  <a id="scenario-data_toml_server"></a>
  **Read a nested TOML configuration table**

  Parse the server section and convert its fields to an integer and a boolean. Checking each conversion distinguishes a valid value from a missing field or an incompatible type.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  TomlServer:
      return: int
      run:
          []char: sectionName := "server\0"
          []char: portKey := "port\0"
          []char: enabledKey := "enabled\0"
          []char: sourceBytes := "[server]\nport = 8080\nenabled = true\n\0"
          const: @char: source := @sourceBytes[0]
          @char: configuration := Standard\malloc(Standard\strlen(source) + 1)
          @char: error := Standard\malloc(200)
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

- [`document\config\toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24159)

  Return the key of a table

  **Call shape [`toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L24159):**

  ```lm2
  document\config\tomlc99\toml_table_key(input_tab)
  ```

  **C implementation:** [toml.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1952)

  Source: [toml.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-150) · [LMX adapter: document.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24153) · [toml.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-151) · [LMX adapter: document.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24153)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_1161bfb9f7724054).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:151 (tomlc99: toml_table_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-151) · [LMX adapter: document.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24153)

- [`document\config\toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24169)

  Return the number of arrays in a table

  **Call shape [`toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L24169):**

  ```lm2
  document\config\tomlc99\toml_table_narr(input_tab)
  ```

  **C implementation:** [toml.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1948)

  Source: [toml.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-144) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163) · [toml.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-145) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_68b9cbed05e47c9a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:145 (tomlc99: toml_table_narr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-145) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163)

- [`document\config\toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24175)

  Return the number of key-values in a table

  **Call shape [`toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L24175):**

  ```lm2
  document\config\tomlc99\toml_table_nkval(input_tab)
  ```

  **C implementation:** [toml.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1946)

  Source: [toml.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-141) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163) · [toml.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-142) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_378a55c6d3ed52a8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:142 (tomlc99: toml_table_nkval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-142) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163)

- [`document\config\toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24181)

  Return the number of sub-tables in a table

  **Call shape [`toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L24181):**

  ```lm2
  document\config\tomlc99\toml_table_ntab(input_tab)
  ```

  **C implementation:** [toml.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-1950)

  Source: [toml.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-147) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163) · [toml.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-148) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_0eade40fe32480b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:148 (tomlc99: toml_table_ntab)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-148) · [LMX adapter: document.lm2:24163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24163)

- [`document\config\toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L23973)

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

  **Call shape [`toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L23973):**

  ```lm2
  document\config\tomlc99\toml_timestamp_in(input_arr input_key)
  ```

  **C implementation:** [toml.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-2354)

  Source: [toml.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-118) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941) · [toml_cat.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=en#line-191)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_17a10be1d9259004).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:118 (tomlc99: toml_timestamp_in)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-118) · [LMX adapter: document.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23941)

- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L23834)

  Convert a UCS char to utf8 code, and return it in buf. Return #bytes used in buf to encode the char, or -1 on error.

  **Call shape [`toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L23834):**

  ```lm2
  document\config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
  ```

  **C implementation:** [toml.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-198)

  Source: [toml.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-193) · [toml.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-157) · [LMX adapter: document.lm2:23825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23825)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_47901208b90c119c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:157 (tomlc99: toml_ucs_to_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-157) · [LMX adapter: document.lm2:23825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23825)

- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L23820)

  Convert a char in utf8 into UCS, and store it in *ret. Return #bytes consumed or -1 on failure.

  **Call shape [`toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L23820):**

  ```lm2
  document\config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
  ```

  **C implementation:** [toml.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-97)

  Source: [toml.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=en#line-93) · [toml.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-156) · [LMX adapter: document.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23810)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_d2ce916e8e035c7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: TOML](https://en.wikipedia.org/wiki/TOML) · [C source: toml.h:156 (tomlc99: toml_utf8_to_ucs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=en#line-156) · [LMX adapter: document.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23810)

- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L23012)

  **Call shape [`yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L23012):**

  ```lm2
  document\config\libyaml\yaml_document_append_mapping_pair(input_document input_mapping input_key input_value)
  ```

  **C implementation:** [api.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1363)

  Source: [yaml.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-960) · [LMX adapter: document.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001) · [yaml.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-951) · [LMX adapter: document.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_e8549628be11afe1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:960 (libyaml: yaml_document_append_mapping_pair)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-960) · [LMX adapter: document.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23001)

- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L22996)

  **Call shape [`yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L22996):**

  ```lm2
  document\config\libyaml\yaml_document_append_sequence_item(input_document input_sequence input_item)
  ```

  **C implementation:** [api.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1335)

  Source: [yaml.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-945) · [LMX adapter: document.lm2:22987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22987) · [yaml.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-937) · [LMX adapter: document.lm2:22987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22987)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f828f9735d289732).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:945 (libyaml: yaml_document_append_sequence_item)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-945) · [LMX adapter: document.lm2:22987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22987)

- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23216)

  **Call shape [`yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23216):**

  ```lm2
  document\config\libyaml\yaml_document_end_event_initialize(input_event input_implicit)
  ```

  **C implementation:** [api.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-781)

  Source: [yaml.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-543) · [LMX adapter: document.lm2:23209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23209) · [yaml.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-536) · [LMX adapter: document.lm2:23209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23209)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_e4b0bb01db806874).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:543 (libyaml: yaml_document_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-543) · [LMX adapter: document.lm2:23209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23209)

- [`document\config\yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L23078)

  **Call shape [`yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L23078):**

  ```lm2
  document\config\libyaml\yaml_document_initialize(input_document input_version_directive input_tag_directives_start input_tag_directives_end input_start_implicit input_end_implicit)
  ```

  **C implementation:** [api.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-1036)

  Source: [yaml.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-834) · [LMX adapter: document.lm2:23063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063) · [yaml.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-818) · [LMX adapter: document.lm2:23063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2bdee284069d4a92).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:834 (libyaml: yaml_document_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-834) · [LMX adapter: document.lm2:23063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23063)

- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23306)

  **Call shape [`yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23306):**

  ```lm2
  document\config\libyaml\yaml_document_start_event_initialize(input_event input_version_directive input_tag_directives_start input_tag_directives_end input_implicit)
  ```

  **C implementation:** [api.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-702)

  Source: [yaml.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-524) · [LMX adapter: document.lm2:23293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293) · [yaml.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-510) · [LMX adapter: document.lm2:23293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_34a292517f1964a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:524 (libyaml: yaml_document_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-524) · [LMX adapter: document.lm2:23293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23293)

- [`document\config\yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23460)

  **Call shape [`yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L23460):**

  ```lm2
  document\config\libyaml\yaml_emitter_close(input_emitter)
  ```

  **C implementation:** [dumper.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-86)

  Source: [yaml.h:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1982) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455) · [yaml.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1976) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1470938906b3d461).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1982 (libyaml: yaml_emitter_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1982) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23169)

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

  **Call shape [`yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L23169):**

  ```lm2
  document\config\libyaml\yaml_emitter_emit(input_emitter input_event)
  ```

  **C implementation:** [emitter.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Femitter.c&lang=en#line-281)

  Source: [yaml.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1956) · [LMX adapter: document.lm2:23162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23162) · [example-reformatter.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_db07db0376b5f832).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1956 (libyaml: yaml_emitter_emit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1956) · [LMX adapter: document.lm2:23162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23162)

- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23465)

  **Call shape [`yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L23465):**

  ```lm2
  document\config\libyaml\yaml_emitter_flush(input_emitter)
  ```

  **C implementation:** [writer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fwriter.c&lang=en#line-32)

  Source: [yaml.h:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2010) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455) · [yaml.h:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2004) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b31cc29627ac10a0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:2010 (libyaml: yaml_emitter_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-2010) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23470)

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

  **Call shape [`yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L23470):**

  ```lm2
  document\config\libyaml\yaml_emitter_initialize(input_emitter)
  ```

  **C implementation:** [api.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-355)

  Source: [yaml.h:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1824) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455) · [example-reformatter.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibyaml%2Ftests%2Fexample-reformatter.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_146a6e56f19d81ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1824 (libyaml: yaml_emitter_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1824) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

- [`document\config\yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23475)

  **Call shape [`yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L23475):**

  ```lm2
  document\config\libyaml\yaml_emitter_open(input_emitter)
  ```

  **C implementation:** [dumper.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fdumper.c&lang=en#line-62)

  Source: [yaml.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1969) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455) · [yaml.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1963) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_dfee24bf8ae67038).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:1969 (libyaml: yaml_emitter_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-1969) · [LMX adapter: document.lm2:23455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23455)

- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23493)

  **Call shape [`yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23493):**

  ```lm2
  document\config\libyaml\yaml_mapping_end_event_initialize(input_event)
  ```

  **C implementation:** [api.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-969)

  Source: [yaml.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-648) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488) · [yaml.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-642) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_bafafde262dd29cf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:648 (libyaml: yaml_mapping_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-648) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23264)

  **Call shape [`yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23264):**

  ```lm2
  document\config\libyaml\yaml_mapping_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  **C implementation:** [api.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-930)

  Source: [yaml.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-635) · [LMX adapter: document.lm2:23251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251) · [yaml.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-626) · [LMX adapter: document.lm2:23251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_eab280842ec8bc29).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:635 (libyaml: yaml_mapping_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-635) · [LMX adapter: document.lm2:23251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23251)

- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23288)

  **Call shape [`yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23288):**

  ```lm2
  document\config\libyaml\yaml_scalar_event_initialize(input_event input_anchor input_tag input_value input_length input_plain_implicit input_quoted_implicit input_style)
  ```

  **C implementation:** [api.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-821)

  Source: [yaml.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-580) · [LMX adapter: document.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269) · [yaml.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-566) · [LMX adapter: document.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_9349c36760223bc5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:580 (libyaml: yaml_scalar_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-580) · [LMX adapter: document.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23269)

- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23498)

  **Call shape [`yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23498):**

  ```lm2
  document\config\libyaml\yaml_sequence_end_event_initialize(input_event)
  ```

  **C implementation:** [api.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-914)

  Source: [yaml.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-616) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488) · [yaml.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-610) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_88cb000880398ea7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:616 (libyaml: yaml_sequence_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-616) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23246)

  **Call shape [`yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23246):**

  ```lm2
  document\config\libyaml\yaml_sequence_start_event_initialize(input_event input_anchor input_tag input_implicit input_style)
  ```

  **C implementation:** [api.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-875)

  Source: [yaml.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-603) · [LMX adapter: document.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233) · [yaml.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-594) · [LMX adapter: document.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d7175f78dfe9b20f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:603 (libyaml: yaml_sequence_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-603) · [LMX adapter: document.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23233)

- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23503)

  **Call shape [`yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23503):**

  ```lm2
  document\config\libyaml\yaml_stream_end_event_initialize(input_event)
  ```

  **C implementation:** [api.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-686)

  Source: [yaml.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-502) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488) · [yaml.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-496) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f94ec5d9acb59493).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:502 (libyaml: yaml_stream_end_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-502) · [LMX adapter: document.lm2:23488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23488)

- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23318)

  **Call shape [`yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L23318):**

  ```lm2
  document\config\libyaml\yaml_stream_start_event_initialize(input_event input_encoding)
  ```

  **C implementation:** [api.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Fsrc%2Fapi.c&lang=en#line-669)

  Source: [yaml.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-490) · [LMX adapter: document.lm2:23311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23311) · [yaml.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-484) · [LMX adapter: document.lm2:23311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23311)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_388ac85491bb65b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: YAML](https://en.wikipedia.org/wiki/YAML) · [C source: yaml.h:490 (libyaml: yaml_stream_start_event_initialize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibyaml%2Finclude%2Fyaml.h&lang=en#line-490) · [LMX adapter: document.lm2:23311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23311)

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

[`toml_array_nelem`](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f17a05b71ce615c8) · [Reference inputs](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L60)

**Practical examples**

- [Sum an array from TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.md#scenario-data_toml_array)
- [Extract an owned string from TOML](../../docs/core_catalog/bindings/help/documents_tomlc99.md#scenario-data_toml_owned_string)
- [Read a nested TOML configuration table](../../docs/core_catalog/bindings/help/documents_tomlc99.md#scenario-data_toml_server)
