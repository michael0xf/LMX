# Configuration formats

Configuration formats — the gb, inih, LibYAML and tomlc99 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\config`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L21187) | Memory, strings, containers, files and system services. |
| LibYAML | [Help](../../docs/core_catalog/bindings/documents_libyaml.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L21327) | YAML scanning, parsing and emitting with explicit parser/emitter and event lifetimes. |
| tomlc99 | [Help](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L22000) | Parse TOML configuration tables and inspect their typed values; parsed arrays borrow their owning TOML table. |
| inih | [Help](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L21232) | INI parsing calls a synchronous handler for parsed entries and reports the first malformed line. |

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

- [`document\config\ini_error_string`](../../docs/core_catalog/bindings/document.lm2#L21195)

  **Call shape:**

  ```lm2
  document\config\gb\ini_error_string(err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb_ini.h:245](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f7a5b65cecd0b080).

- [`document\config\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L21209)

  **Call shape:**

  ```lm2
  document\config\gb\ini_parse(filename := input_filename; handler_func := input_handler_func; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb_ini.h:242](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1c8fd6913e4e8f25).

- [`document\config\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L21223)

  **Call shape:**

  ```lm2
  document\config\gb\ini_parse_file(file := input_file; handler_func := input_handler_func; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb_ini.h:243](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_475832fbac434872).

- [`document\config\inih\ini_parse`](../../docs/core_catalog/bindings/document.lm2#L21265)

  Parse given INI-style file. May have [section]s, name=value pairs (whitespace stripped), and comments starting with ';' (semicolon). Section is "" if name=value pair parsed before any section heading. name:value pairs are also supported as a concession to Python's configparser.

  **Call shape:**

  ```lm2
  document\config\inih\ini_parse(filename := input_filename; handler := input_handler; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ini.c:279](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L279) · [ini.h:69](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_a7d97347b980a1f3).

- [`document\config\inih\ini_parse_file`](../../docs/core_catalog/bindings/document.lm2#L21314)

  Same as ini_parse(), but takes a FILE* instead of filename. This doesn't close the file when it's finished -- the caller must do that.

  **Call shape:**

  ```lm2
  document\config\inih\ini_parse_file(file := input_file; handler := input_handler; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ini.c:272](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L272) · [ini.h:84](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_9a260b6f922c351c).

- [`document\config\ini_parse_stream`](../../docs/core_catalog/bindings/document.lm2#L21248)

  Same as ini_parse(), but takes an ini_reader function pointer instead of filename. Used for implementing custom or string-based I/O (see also ini_parse_string).

  **Call shape:**

  ```lm2
  document\config\inih\ini_parse_stream(reader := input_reader; stream := input_stream; handler := input_handler; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ini.c:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L94) · [ini.h:88](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_40fc52218d9c1768).

- [`document\config\ini_parse_string`](../../docs/core_catalog/bindings/document.lm2#L21280)

  Same as ini_parse(), but takes a zero-terminated string with the INI data instead of a file. Useful for parsing INI data from a network socket or which is already in memory.

  **Call shape:**

  ```lm2
  document\config\inih\ini_parse_string(string := input_string; handler := input_handler; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ini.c:320](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L320) · [ini.h:94](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_1117ef09b39579e4).

- [`document\config\ini_parse_string_length`](../../docs/core_catalog/bindings/document.lm2#L21298)

  Same as ini_parse_string(), but takes a string and its length, avoiding strlen(). Useful for parsing INI data from a network socket or which is already in memory, or interfacing with C++ std::string_view.

  **Call shape:**

  ```lm2
  document\config\inih\ini_parse_string_length(string := input_string; length := input_length; handler := input_handler; user := input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ini.c:325](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.c#L325) · [ini.h:99](https://github.com/benhoyt/inih/blob/18d8e283993c752731d31176241f9da136454789/ini.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_inih.md#method-capi_9e33c6ee265ffd85).

- [`document\config\toml_parse`](../../docs/core_catalog/bindings/document.lm2#L22385)

  Parse a string containing the full config. Return a table on success, or 0 otherwise. Caller must toml_free(the-return-value) after use.

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_parse(conf := input_conf; errbuf := input_errbuf; errbufsz := input_errbufsz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:51](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L51) · [toml.h:55](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_e9da4580c34079bf).

- [`document\config\toml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L22369)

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

  Source: [toml.h:46](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L46) · [toml.h:49](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_a7e2c8a4373ace87).

- [`document\config\yaml_parser_delete`](../../docs/core_catalog/bindings/document.lm2#L21880)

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

  Source: [yaml.h:1332](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1332) · [example-reformatter.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_ff77ab45a161a1e3).

- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/bindings/document.lm2#L21872)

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

  Source: [yaml.h:1323](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1323) · [example-reformatter.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_0b9aafe4da5a38ce).

- [`document\config\yaml_parser_load`](../../docs/core_catalog/bindings/document.lm2#L21729)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_parser_load(parser := input_parser; document := input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1457](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1457)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_123d0afba056685c).

- [`document\config\yaml_parser_parse`](../../docs/core_catalog/bindings/document.lm2#L21741)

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

  Source: [yaml.h:1432](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1432) · [example-reformatter.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_3c71e56ca4bb5cc4).

- [`document\config\yaml_parser_scan`](../../docs/core_catalog/bindings/document.lm2#L21766)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_parser_scan(parser := input_parser; token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1408](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1408)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1d61867547553cc2).

- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L21706)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_parser_set_encoding(parser := input_parser; encoding := input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1384](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1384)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_4fd6a018efd7f0d5).

- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/bindings/document.lm2#L21754)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_parser_set_input(parser := input_parser; handler := input_handler; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1373](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1373)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1c3463a2b87c72db).

- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/document.lm2#L21717)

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

  Source: [yaml.h:1361](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1361) · [example-reformatter.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_4cb66fe9f4078aed).

- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/document.lm2#L21695)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_parser_set_input_string(parser := input_parser; input := input_input; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1347](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1347)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_a8565292d2ff7967).

<a id="example-capi_1117ef09b39579e4"></a>
### Call template: `document\config\ini_parse_string`

Parse [app] followed by an unterminated [broken section header and check that the error line is 2.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_text_hash_extra_inih_readonly_char_e6799d0278: string
        c.ini_handler: handler
        @: user
        return: int
        run:
            return: document\config\ini_parse_string(string := string; handler := handler; user := user)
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

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L56) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lm2#L71)

Test execution status: `NOT_RUN`.

<a id="purpose-lookup"></a>
## Value lookup and conversion

TOML distinguishes table-key lookup from array-index access. Typed queries check the value representation; key presence and successful conversion are separate checks.

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `document`, `event`, `tab` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `idx`, `key`, `index`, `anchor` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |

- [`document\config\toml_array_at`](../../docs/core_catalog/bindings/document.lm2#L22158)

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

  Source: [toml.h:102](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L102) · [toml.h:103](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_9210f89c0c483df3).

- [`document\config\toml_array_type`](../../docs/core_catalog/bindings/document.lm2#L22026)

  For array kind 'v'alue, return the type of values i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0 if unknown

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_array_type(arr := input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:132](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L132) · [toml.h:136](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_637e536d5d965baf).

- [`document\config\toml_bool_at`](../../docs/core_catalog/bindings/document.lm2#L22110)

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

  Source: [toml.h:98](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L98) · [toml_cat.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_b4e770b49faa2f07).

- [`document\config\toml_double_at`](../../docs/core_catalog/bindings/document.lm2#L22116)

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

  Source: [toml.h:100](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L100) · [toml_cat.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f21c5d51df147b8d).

- [`document\config\toml_int_at`](../../docs/core_catalog/bindings/document.lm2#L22122)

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

  Source: [toml.h:99](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L99) · [toml_cat.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_4374b2a1f03ccada).

- [`document\config\toml_key_exists`](../../docs/core_catalog/bindings/document.lm2#L22229)

  ... returns 1 if key exists in tab, 0 otherwise

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_key_exists(tab := input_tab; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:109](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L109) · [toml.h:110](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_59e49fa8ca06d773).

- [`document\config\toml_raw_at`](../../docs/core_catalog/bindings/document.lm2#L22146)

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

  Source: [toml.h:167](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L167) · [toml_json.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_ac66702396f1ee0a).

- [`document\config\toml_string_at`](../../docs/core_catalog/bindings/document.lm2#L22129)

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

  Source: [toml.h:96](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L96) · [toml.h:97](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_01b0211771c2d7b3).

- [`document\config\toml_table_at`](../../docs/core_catalog/bindings/document.lm2#L22169)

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

  Source: [toml.h:104](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L104) · [toml_json.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_84c3a3ce64cc9632).

- [`document\config\toml_timestamp_at`](../../docs/core_catalog/bindings/document.lm2#L22135)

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

  Source: [toml.h:101](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L101) · [toml_cat.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_c38484a05faf165c).

- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21640)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_alias_event_initialize(event := input_event; anchor := input_anchor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:555](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_aa8772a89603b566).

- [`document\config\yaml_document_get_node`](../../docs/core_catalog/bindings/document.lm2#L21392)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_get_node(document := input_document; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:862](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L862)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_374859ede9aab319).

- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/document.lm2#L21793)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_get_root_node(document := input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:881](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_407a4af8de805eae).

- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L21783)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_get_max_nest_level()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [yaml.h:1477](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1477)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1a91736824a0826b).

- [`document\config\yaml_get_version`](../../docs/core_catalog/bindings/document.lm2#L21902)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_get_version(major := input_major; minor := input_minor; patch := input_patch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:70](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_c51473f694120975).

- [`document\config\yaml_get_version_string`](../../docs/core_catalog/bindings/document.lm2#L21775)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_get_version_string()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [yaml.h:59](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_fe32af449fdb6bfb).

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

[LMX example](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L42) · [LMX test](../../docs/core_catalog/bindings/documents_libyaml.help.lm2#L54)

Test execution status: `NOT_RUN`.

<a id="purpose-update"></a>
## Updating and writing

Build a YAML document from scalars, sequences and mappings, then pass it to the emitter. Emitter options control width, indentation and representation; cleanup releases the associated objects.

| Arguments | Meaning and use |
| --- | --- |
| `emitter`, `document`, `event`, `token` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `value`, `length`, `output`, `size`, `size_written`, `file`, `handler`, `data` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `style`, `canonical`, `encoding`, `indent`, `width`, `line_break`, `unicode` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_set_memutil`](../../docs/core_catalog/bindings/document.lm2#L22276)

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_set_memutil(xxmalloc := input_xxmalloc; xxfree := input_xxfree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:158](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_6addb3a4df304d5a).

- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/document.lm2#L21348)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_add_mapping(document := input_document; tag := input_tag; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:931](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d208e0a9f6c2cf40).

- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/document.lm2#L21366)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_add_scalar(document := input_document; tag := input_tag; value := input_value; length := input_length; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:898](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_75203c21606f8642).

- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/document.lm2#L21380)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_add_sequence(document := input_document; tag := input_tag; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:915](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_616ae835c8c7f099).

- [`document\config\yaml_document_delete`](../../docs/core_catalog/bindings/document.lm2#L21801)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_delete(document := input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:847](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L847)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2d3a77310999549b).

- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/bindings/document.lm2#L21834)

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

  Source: [yaml.h:1833](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1833) · [example-reformatter.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_026502298859ccb8).

- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/bindings/document.lm2#L21543)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_dump(emitter := input_emitter; document := input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1999](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1999)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_519ad1ebd882cc1f).

- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/document.lm2#L21468)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_set_break(emitter := input_emitter; line_break := input_line_break)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1939](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1939)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_47cd6092b191ed54).

- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/document.lm2#L21490)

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

  Source: [yaml.h:1899](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1899) · [example-reformatter.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_0daf0d54090aca0e).

- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/document.lm2#L21479)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_set_encoding(emitter := input_emitter; encoding := input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1888](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1888)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2f7502fa4e4616bc).

- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/document.lm2#L21500)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_set_indent(emitter := input_emitter; indent := input_indent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1909](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1909)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_3ef51ff19062bd6d).

- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/document.lm2#L21568)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output(emitter := input_emitter; handler := input_handler; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1877](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1877)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_a3553ff50ea31b1a).

- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/document.lm2#L21531)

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

  Source: [yaml.h:1865](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1865) · [example-reformatter.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_298c088b0780f441).

- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/document.lm2#L21457)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_set_output_string(emitter := input_emitter; output := input_output; size := input_size; size_written := input_size_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1851](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1851)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b87d3db75bc675f6).

- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/document.lm2#L21510)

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

  Source: [yaml.h:1929](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1929) · [example-reformatter.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d7e71f1a79311bca).

- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/document.lm2#L21520)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_set_width(emitter := input_emitter; width := input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1919](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1919)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f3e7d40768469049).

- [`document\config\yaml_event_delete`](../../docs/core_catalog/bindings/document.lm2#L21862)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_event_delete(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:657](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L657)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_5adb1a7fb7cbbba3).

- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/document.lm2#L21334)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_set_max_nest_level(max := input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1491](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1491)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b61e8c0853d4a3dc).

- [`document\config\yaml_token_delete`](../../docs/core_catalog/bindings/document.lm2#L21889)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_token_delete(token := input_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:345](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_41d5ade9f8a89567).

<a id="purpose-structure"></a>
## Objects, arrays and resources

Traverse TOML tables and arrays within their parsed document. YAML sequence items and mapping pairs connect nodes; deleting the document releases those nodes.

| Arguments | Meaning and use |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |
| `value`, `length` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_array_in`](../../docs/core_catalog/bindings/document.lm2#L22241)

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

  Source: [toml.h:120](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L120) · [toml.h:121](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_77e21fd890345d6b).

- [`document\config\toml_array_key`](../../docs/core_catalog/bindings/document.lm2#L22009)

  Return the key of an array

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_array_key(arr := input_arr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:138](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L138) · [toml.h:139](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_9f74ed88731bde31).

- [`document\config\toml_array_kind`](../../docs/core_catalog/bindings/document.lm2#L22019)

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

  Source: [toml.h:129](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L129) · [toml.h:130](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_6bac848a8e56de2f).

- [`document\config\toml_array_nelem`](../../docs/core_catalog/bindings/document.lm2#L22036)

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

  Source: [toml.h:94](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L94) · [toml.h:95](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_f17a05b71ce615c8).

- [`document\config\toml_bool_in`](../../docs/core_catalog/bindings/document.lm2#L22181)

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

  Source: [toml.h:114](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L114) · [toml_cat.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_ea0cd8ac819a0185).

- [`document\config\toml_double_in`](../../docs/core_catalog/bindings/document.lm2#L22187)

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

  Source: [toml.h:116](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L116) · [toml_cat.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_730875c89f027077).

- [`document\config\toml_free`](../../docs/core_catalog/bindings/document.lm2#L22396)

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

  Source: [toml.h:58](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L58) · [toml.h:62](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_7a6fd6cc0cb8d1f7).

- [`document\config\toml_int_in`](../../docs/core_catalog/bindings/document.lm2#L22193)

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

  Source: [toml.h:115](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L115) · [toml_cat.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_bb64740d2b42fc09).

- [`document\config\toml_key_in`](../../docs/core_catalog/bindings/document.lm2#L22265)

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

  Source: [toml.h:107](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L107) · [toml.h:108](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_013ef6d12a9986db).

- [`document\config\toml_raw_in`](../../docs/core_catalog/bindings/document.lm2#L22217)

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

  Source: [toml.h:166](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L166) · [toml_json.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_84c69666f59c6af0).

- [`document\config\toml_rtob`](../../docs/core_catalog/bindings/document.lm2#L22342)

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

  Source: [toml.c:2054](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L2054) · [toml.h:169](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_e50847cc2583c521).

- [`document\config\toml_rtod`](../../docs/core_catalog/bindings/document.lm2#L22313)

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_rtod(s := input_s; ret := input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:171](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_3b2dc3718998dc4e).

- [`document\config\toml_rtod_ex`](../../docs/core_catalog/bindings/document.lm2#L22329)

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

  Source: [toml.h:172](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L172) · [toml_json.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_8568099e3eb2b62c).

- [`document\config\toml_rtoi`](../../docs/core_catalog/bindings/document.lm2#L22289)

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

  Source: [toml.c:2072](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L2072) · [toml.h:170](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_aa4ef7b1d4a1edb2).

- [`document\config\toml_rtos`](../../docs/core_catalog/bindings/document.lm2#L22354)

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

  Source: [toml.h:168](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L168) · [toml_json.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_67f34b1f9c2c77e8).

- [`document\config\toml_rtots`](../../docs/core_catalog/bindings/document.lm2#L22301)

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

  Source: [toml.h:173](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L173) · [toml_json.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_27222b4a885694a1).

- [`document\config\toml_string_in`](../../docs/core_catalog/bindings/document.lm2#L22200)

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

  Source: [toml.h:111](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L111) · [toml.h:112](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_0094f31730766ec6).

- [`document\config\toml_table_in`](../../docs/core_catalog/bindings/document.lm2#L22252)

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

  Source: [toml.h:123](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L123) · [toml_json.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_75f98c4e30a945af).

- [`document\config\toml_table_key`](../../docs/core_catalog/bindings/document.lm2#L22047)

  Return the key of a table

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_table_key(tab := input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:150](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L150) · [toml.h:151](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_1161bfb9f7724054).

- [`document\config\toml_table_narr`](../../docs/core_catalog/bindings/document.lm2#L22057)

  Return the number of arrays in a table

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_table_narr(tab := input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:144](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L144) · [toml.h:145](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_68b9cbed05e47c9a).

- [`document\config\toml_table_nkval`](../../docs/core_catalog/bindings/document.lm2#L22063)

  Return the number of key-values in a table

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_table_nkval(tab := input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:141](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L141) · [toml.h:142](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_378a55c6d3ed52a8).

- [`document\config\toml_table_ntab`](../../docs/core_catalog/bindings/document.lm2#L22069)

  Return the number of sub-tables in a table

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_table_ntab(tab := input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.h:147](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L147) · [toml.h:148](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_0eade40fe32480b6).

- [`document\config\toml_timestamp_in`](../../docs/core_catalog/bindings/document.lm2#L22206)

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

  Source: [toml.h:118](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L118) · [toml_cat.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_17a10be1d9259004).

- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/document.lm2#L22083)

  Convert a UCS char to utf8 code, and return it in buf. Return #bytes used in buf to encode the char, or -1 on error.

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_ucs_to_utf8(code := input_code; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.c:193](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L193) · [toml.h:157](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_47901208b90c119c).

- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/document.lm2#L22098)

  Convert a char in utf8 into UCS, and store it in *ret. Return #bytes consumed or -1 on failure.

  **Call shape:**

  ```lm2
  document\config\tomlc99\toml_utf8_to_ucs(orig := input_orig; len := input_len; ret := input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [toml.c:93](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L93) · [toml.h:156](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_tomlc99.md#method-capi_d2ce916e8e035c7e).

- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/document.lm2#L21422)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_append_mapping_pair(document := input_document; mapping := input_mapping; key := input_key; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:960](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L960)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_e8549628be11afe1).

- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/document.lm2#L21406)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_append_sequence_item(document := input_document; sequence := input_sequence; item := input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:945](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L945)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f828f9735d289732).

- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21664)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_end_event_initialize(event := input_event; implicit := input_implicit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:543](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_e4b0bb01db806874).

- [`document\config\yaml_document_initialize`](../../docs/core_catalog/bindings/document.lm2#L21442)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_initialize(document := input_document; version_directive := input_version_directive; tag_directives_start := input_tag_directives_start; tag_directives_end := input_tag_directives_end; start_implicit := input_start_implicit; end_implicit := input_end_implicit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:834](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L834)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_2bdee284069d4a92).

- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21682)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_document_start_event_initialize(event := input_event; version_directive := input_version_directive; tag_directives_start := input_tag_directives_start; tag_directives_end := input_tag_directives_end; implicit := input_implicit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:524](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_34a292517f1964a0).

- [`document\config\yaml_emitter_close`](../../docs/core_catalog/bindings/document.lm2#L21811)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_close(emitter := input_emitter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1982](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1982)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_1470938906b3d461).

- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/bindings/document.lm2#L21555)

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

  Source: [yaml.h:1956](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1956) · [example-reformatter.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_db07db0376b5f832).

- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/bindings/document.lm2#L21816)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_flush(emitter := input_emitter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:2010](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L2010)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_b31cc29627ac10a0).

- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/document.lm2#L21821)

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

  Source: [yaml.h:1824](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1824) · [example-reformatter.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libyaml/tests/example-reformatter.c#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_146a6e56f19d81ea).

- [`document\config\yaml_emitter_open`](../../docs/core_catalog/bindings/document.lm2#L21826)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_emitter_open(emitter := input_emitter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:1969](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L1969)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_dfee24bf8ae67038).

- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21844)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_mapping_end_event_initialize(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:648](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L648)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_bafafde262dd29cf).

- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21586)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_mapping_start_event_initialize(event := input_event; anchor := input_anchor; tag := input_tag; implicit := input_implicit; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:635](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L635)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_eab280842ec8bc29).

- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21628)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_scalar_event_initialize(event := input_event; anchor := input_anchor; tag := input_tag; value := input_value; length := input_length; plain_implicit := input_plain_implicit; quoted_implicit := input_quoted_implicit; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:580](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_9349c36760223bc5).

- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21849)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_sequence_end_event_initialize(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:616](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_88cb000880398ea7).

- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21604)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_sequence_start_event_initialize(event := input_event; anchor := input_anchor; tag := input_tag; implicit := input_implicit; style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:603](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_d7175f78dfe9b20f).

- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21854)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_stream_end_event_initialize(event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:502](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_f94ec5d9acb59493).

- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/document.lm2#L21652)

  **Call shape:**

  ```lm2
  document\config\libyaml\yaml_stream_start_event_initialize(event := input_event; encoding := input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [yaml.h:490](https://github.com/yaml/libyaml/blob/1ebd83d894d4fc476a23977e85a2164c28aadf6b/include/yaml.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/documents_libyaml.md#method-capi_388ac85491bb65b4).

<a id="example-capi_f17a05b71ce615c8"></a>
### Call template: `document\config\toml_array_nelem`

Count the three elements in values = [1, 2, 3].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_documents_tomlc99_readonly_toml_array_t_62bd090f6e: arr
        return: int
        run:
            return: document\config\toml_array_nelem(arr := arr)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `arr` | Non-null toml_array_t returned by toml_array_in(root, "values") after successfully parsing values = [1, 2, 3]. |

Conditions of this example:

- Keep the parsed root alive through the call; release it with toml_free after all borrowed arrays are finished.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/documents_tomlc99.help.lm2#L59)

Test execution status: `NOT_RUN`.
