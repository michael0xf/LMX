# Clients, servers and connection options

Clients, servers and connection options — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L923) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-connection"></a>
## Clients, servers and connection options

A URI specifies addresses and connection options. Create a client or client pool from it; server descriptions expose the selected node and its properties.

### URIs and connection options

| Arguments | Meaning and use |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |

- [`db\document\mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L10414)

  **Call shape [`mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L10414):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_copy(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2782)

  Source: [mongoc-uri.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-96) · [LMX adapter: db.lm2:10408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10408) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d078dbf5fb014f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L11532)

  **Upstream usage excerpt:**

  ```c
     }

     bson_destroy(&query);
     mongoc_cursor_destroy(cursor);
     mongoc_collection_destroy(collection);
     mongoc_uri_destroy(uri);
     mongoc_client_destroy(client);
     mongoc_cleanup();

     return EXIT_SUCCESS;
  }
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L11532):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_destroy(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2757)

  Source: [mongoc-uri.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-99) · [LMX adapter: db.lm2:11527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11527) · [example-client.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3df85042f3978a77).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L10252)

  **Call shape [`mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L10252):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_appname(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2618)

  Source: [mongoc-uri.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-198) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9436187ef9989d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L10258)

  **Call shape [`mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L10258):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_auth_mechanism(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2156)

  Source: [mongoc-uri.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-207) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b512477c2ea7b9dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L10264)

  **Call shape [`mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L10264):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_auth_source(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2541)

  Source: [mongoc-uri.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-192) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9995ba44a4e32cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L10332)

  **Call shape [`mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L10332):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_compressors(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2673)

  Source: [mongoc-uri.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-126) · [LMX adapter: db.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10326) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_55b03820572c7367).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L10354)

  **Call shape [`mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L10354):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_hosts(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2125)

  Source: [mongoc-uri.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-111) · [LMX adapter: db.lm2:10348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10348) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_52a1fb48ab2be4d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L2098)

  **Call shape [`mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L2098):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_mechanism_properties(input_uri input_properties)
  ```

  **C implementation:** [mongoc-uri.c:2190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2190)

  Source: [mongoc-uri.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-213) · [LMX adapter: db.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2089) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2089)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_450736d418ac3d47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2057)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as bool, or 'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2057):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_bool(input_uri input_option input_fallback)
  ```

  <a id="worked-capi_ba3364b07a9d07c4"></a>
  **LMX example · `mongoc_uri_get_option_as_bool`**

  Record the answer from `mongoc_uri_get_option_as_bool` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db\document\mongo_c_driver\mongoc_uri_get_option_as_bool(uri option fallback)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_uri_get_option_as_bool --

  Checks if the URI 'option' is set and of correct type (bool).

  If not set, or set to invalid type, 'fallback' is returned.

  NOTE: 'option' is case*in*sensitive.

  </details>

  **C implementation:** [mongoc-uri.c:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3336)

  Source: [mongoc-uri.c:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3318) · [mongoc-uri.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-159) · [LMX adapter: db.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2044)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ba3364b07a9d07c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2021)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as int32 (and not 0), or
  'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2021):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_int32(input_uri input_option input_fallback)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_uri_get_option_as_int32 --

  Checks if the URI 'option' is set and of correct type (int32).
  The special value '0' is considered as "unset".
  This is so users can provide
  sprintf("mongodb://localhost/?option=%d", myvalue) style connection
  strings, and still apply default values.

  If not set, or set to invalid type, 'fallback' is returned.

  NOTE: 'option' is case*in*sensitive.

  </details>

  **C implementation:** [mongoc-uri.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2974)

  Source: [mongoc-uri.c:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2951) · [mongoc-uri.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-153) · [LMX adapter: db.lm2:2008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2008)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1c97562fcbd7e38b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2039)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as int64 or int32 (and not 0), or
  'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2039):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_int64(input_uri input_option input_fallback)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_uri_get_option_as_int64 --

  Checks if the URI 'option' is set and of correct type (int32 or
  int64).
  The special value '0' is considered as "unset".
  This is so users can provide
  sprintf("mongodb://localhost/?option=%" PRId64, myvalue) style
  connection strings, and still apply default values.

  If not set, or set to invalid type, 'fallback' is returned.

  NOTE: 'option' is case*in*sensitive.

  </details>

  **C implementation:** [mongoc-uri.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3189)

  Source: [mongoc-uri.c:3165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3165) · [mongoc-uri.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-156) · [LMX adapter: db.lm2:2026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2026)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d0f3917436d16b99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L2003)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as utf8, or 'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L2003):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_utf8(input_uri input_option input_fallback)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_uri_get_option_as_utf8 --

  Checks if the URI 'option' is set and of correct type (utf8).

  If not set, or set to invalid type, 'fallback' is returned.

  NOTE: 'option' is case*in*sensitive.

  </details>

  **C implementation:** [mongoc-uri.c:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3423)

  Source: [mongoc-uri.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3405) · [mongoc-uri.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-162) · [LMX adapter: db.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1991)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a907e5f1f5170d5c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L10344)

  **Call shape [`mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L10344):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_options(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2749)

  Source: [mongoc-uri.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-129) · [LMX adapter: db.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10326) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7bb1333b7b9cf71a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L10276)

  **Call shape [`mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L10276):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_password(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2476)

  Source: [mongoc-uri.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-132) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_65d3e51948e99c80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L10282)

  **Call shape [`mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L10282):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_replica_set(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2133)

  Source: [mongoc-uri.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-177) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_16e228ff3e773f8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L10294)

  **Call shape [`mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L10294):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_srv_hostname(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2717)

  Source: [mongoc-uri.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-114) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ad0ae2133b0b8a06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L10300)

  **Call shape [`mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L10300):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_srv_service_name(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2733)

  Source: [mongoc-uri.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-117) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_39134cc9562c7843).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L10306)

  **Call shape [`mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L10306):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_string(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2822)

  Source: [mongoc-uri.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-180) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d14208666be44af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L10322)

  **Call shape [`mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L10322):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_tls(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2902)

  Source: [mongoc-uri.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-219) · [LMX adapter: db.lm2:10316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10316) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1c4a40beba2ea27c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L10312)

  **Call shape [`mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L10312):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_username(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2446)

  Source: [mongoc-uri.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-183) · [LMX adapter: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bc79a88dcc098b35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L1986)

  **Call shape [`mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L1986):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_has_option(input_uri input_key)
  ```

  **C implementation:** [mongoc-uri.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-683)

  Source: [mongoc-uri.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-138) · [LMX adapter: db.lm2:1978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1978) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d325b4939ffc460).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L1216)

  **Call shape [`mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L1216):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new(input_uri_string)
  ```

  **C implementation:** [mongoc-uri.c:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2414)

  Source: [mongoc-uri.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-102) · [LMX adapter: db.lm2:1211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1211)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8f7de9759ebdccb0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L1401)

  **Call shape [`mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L1401):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new_for_host_port(input_hostname input_port)
  ```

  **C implementation:** [mongoc-uri.c:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2429)

  Source: [mongoc-uri.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-108) · [LMX adapter: db.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1394)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c0c35c7a88ecee8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L1172)

  **Call shape [`mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L1172):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_bool(input_key)
  ```

  **C implementation:** [mongoc-uri.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-708)

  Source: [mongoc-uri.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-147) · [LMX adapter: db.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1167)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e7b026ce21143a32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L1177)

  **Call shape [`mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L1177):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_int32(input_key)
  ```

  **C implementation:** [mongoc-uri.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-690)

  Source: [mongoc-uri.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-141) · [LMX adapter: db.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1167)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ca275019f6330c1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L1182)

  **Call shape [`mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L1182):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_int64(input_key)
  ```

  **C implementation:** [mongoc-uri.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-702)

  Source: [mongoc-uri.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-144) · [LMX adapter: db.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1167)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_85f7f4a6530d73cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L1187)

  **Call shape [`mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L1187):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_utf8(input_key)
  ```

  **C implementation:** [mongoc-uri.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-731)

  Source: [mongoc-uri.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-150) · [LMX adapter: db.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1167)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1b4665a4b53def7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L7599)

  **Call shape [`mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L7599):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_appname(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2627)

  Source: [mongoc-uri.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-201) · [LMX adapter: db.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7591) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_945a8dea5769f6ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L7606)

  **Call shape [`mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L7606):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_auth_mechanism(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2171)

  Source: [mongoc-uri.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-210) · [LMX adapter: db.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7591) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c2f9ad2edc3663be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L7613)

  **Call shape [`mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L7613):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_auth_source(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2594)

  Source: [mongoc-uri.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-195) · [LMX adapter: db.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7591) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a969a4ef23257c4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L7620)

  **Call shape [`mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L7620):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_compressors(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2645)

  Source: [mongoc-uri.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-204) · [LMX adapter: db.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7591) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4e6f4d556e23c1fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L7712)

  **Call shape [`mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L7712):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_mechanism_properties(input_uri input_properties)
  ```

  **C implementation:** [mongoc-uri.c:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2213)

  Source: [mongoc-uri.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-216) · [LMX adapter: db.lm2:7703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7703) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:7703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7703)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_23921da34b73d879).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L7698)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L7698):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_bool(input_uri input_option input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_uri_set_option_as_bool --

  Sets a URI option 'after the fact'. Allows users to set individual
  URI options without passing them as a connection string.

  Only allows a set of known options to be set.

  see: mongoc_uri_option_is_bool ().

  Does in-place-update of the option BSON if 'option' is already set.
  Appends the option to the end otherwise.

  NOTE: If 'option' is already set, and is of invalid type, this
  function will return false.

  NOTE: 'option' is case*in*sensitive.

  </details>

  **C implementation:** [mongoc-uri.c:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3377)

  Source: [mongoc-uri.c:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3351) · [mongoc-uri.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-171) · [LMX adapter: db.lm2:7685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7685)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_efa18e29127900a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L7662)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L7662):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_int32(input_uri input_option input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_uri_set_option_as_int32 --

  Sets a URI option 'after the fact'. Allows users to set individual
  URI options without passing them as a connection string.

  Only allows a set of known options to be set.

  see: mongoc_uri_option_is_int32 ().

  Does in-place-update of the option BSON if 'option' is already set.
  Appends the option to the end otherwise.

  NOTE: If 'option' is already set, and is of invalid type, this
  function will return false.

  NOTE: 'option' is case*in*sensitive.

  </details>

  **C implementation:** [mongoc-uri.c:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3030)

  Source: [mongoc-uri.c:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3004) · [mongoc-uri.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-165) · [LMX adapter: db.lm2:7649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7649)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_70eb292e2e4853ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L7680)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L7680):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_int64(input_uri input_option input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_uri_set_option_as_int64 --

  Sets a URI option 'after the fact'. Allows users to set individual
  URI options without passing them as a connection string.

  Only allows a set of known options to be set.

  see: mongoc_uri_option_is_int64 ().

  Does in-place-update of the option BSON if 'option' is already set.
  Appends the option to the end otherwise.

  NOTE: If 'option' is already set, and is of invalid type, this
  function will return false.

  NOTE: 'option' is case*in*sensitive.

  </details>

  **C implementation:** [mongoc-uri.c:3234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3234)

  Source: [mongoc-uri.c:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3208) · [mongoc-uri.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-168) · [LMX adapter: db.lm2:7667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7667)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e74fa116d9925d90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L7644)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L7644):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_utf8(input_uri input_option input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_uri_set_option_as_utf8 --

  Sets a URI option 'after the fact'. Allows users to set individual
  URI options without passing them as a connection string.

  Only allows a set of known options to be set.

  see: mongoc_uri_option_is_utf8 ().

  If the option is not already set, this function will append it to
  the end of the options bson. NOTE: If the option is already set the entire
  options bson will be overwritten, containing the new option=value
  (at the same position).

  NOTE: If 'option' is already set, and is of invalid type, this
  function will return false.

  NOTE: 'option' must be valid utf8.

  NOTE: 'option' is case*in*sensitive.

  </details>

  **C implementation:** [mongoc-uri.c:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3468)

  Source: [mongoc-uri.c:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3438) · [mongoc-uri.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-174) · [LMX adapter: db.lm2:7632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7632)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f95090464bd1f5c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L7575)

  **Call shape [`mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L7575):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_password(input_uri input_password)
  ```

  **C implementation:** [mongoc-uri.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2484)

  Source: [mongoc-uri.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-135) · [LMX adapter: db.lm2:7567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7567) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f697f0bc29057865).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L7587)

  **Call shape [`mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L7587):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_username(input_uri input_username)
  ```

  **C implementation:** [mongoc-uri.c:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2454)

  Source: [mongoc-uri.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-186) · [LMX adapter: db.lm2:7579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7579) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_304315fbb9860df3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L1163)

  **Call shape [`mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L1163):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_unescape(input_escaped_string)
  ```

  **C implementation:** [mongoc-uri.c:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2830)

  Source: [mongoc-uri.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-222) · [LMX adapter: db.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1158)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b4d8d87ad0a39178).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Client pools

| Arguments | Meaning and use |
| --- | --- |
| `pool`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `uri`, `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Pool limit, application name, Server API version and client-driver metadata. A custom wait handler receives its user_data. |

- [`db\document\mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4609)

  **Call shape [`mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4609):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_append_metadata(input_pool input_name input_version input_platform)
  ```

  **C implementation:** [mongoc-client-pool.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-716)

  Source: [mongoc-client-pool.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-91) · [LMX adapter: db.lm2:4600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4600)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89aee5d3efe9f70a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L10925)

  **Call shape [`mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L10925):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_destroy(input_pool)
  ```

  **C implementation:** [mongoc-client-pool.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-236)

  Source: [mongoc-client-pool.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-48) · [LMX adapter: db.lm2:10921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10921)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bf07ef6233e83b77).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L4726)

  **Call shape [`mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L4726):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_max_size(input_pool input_max_pool_size)
  ```

  <a id="worked-capi_973c7be0a802fbd5"></a>
  **LMX example · `mongoc_client_pool_max_size`**

  Count calls to `mongoc_client_pool_max_size` while processing the next item.

  ```lm2
  if: hasItem
      db\document\mongo_c_driver\mongoc_client_pool_max_size(pool max_pool_size)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [mongoc-client-pool.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-559)

  Source: [mongoc-client-pool.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-60) · [LMX adapter: db.lm2:4720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4720)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_973c7be0a802fbd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L10394)

  **Call shape [`mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L10394):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_new(input_uri)
  ```

  **C implementation:** [mongoc-client-pool.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-130)

  Source: [mongoc-client-pool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-42) · [LMX adapter: db.lm2:10388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10388) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_08577ad01fafe484).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L10912)

  **Call shape [`mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L10912):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_pop(input_pool)
  ```

  **C implementation:** [mongoc-client-pool.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-317)

  Source: [mongoc-client-pool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-51) · [LMX adapter: db.lm2:10907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10907)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f63dbe66ad09ad6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L4715)

  **Call shape [`mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L4715):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_push(input_pool input_client)
  ```

  **C implementation:** [mongoc-client-pool.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-443)

  Source: [mongoc-client-pool.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-54) · [LMX adapter: db.lm2:4708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4708) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4708)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4cca9255285057ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4595)

  **Call shape [`mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4595):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_appname(input_pool input_appname)
  ```

  **C implementation:** [mongoc-client-pool.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-644)

  Source: [mongoc-client-pool.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-74) · [LMX adapter: db.lm2:4588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4588)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a09bbfa8594770a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4649)

  **Call shape [`mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4649):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_server_api(input_pool input_api input_error)
  ```

  **C implementation:** [mongoc-client-pool.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-668)

  Source: [mongoc-client-pool.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-82) · [LMX adapter: db.lm2:4639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4639) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4639)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd6b4bec49a7caee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4661)

  **Call shape [`mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4661):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_ssl_opts(input_pool input_opts)
  ```

  **C implementation:** [mongoc-client-pool.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-78)

  Source: [mongoc-client-pool.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-64) · [LMX adapter: db.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4654)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_072c61ae7790f632).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L10917)

  **Call shape [`mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L10917):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_try_pop(input_pool)
  ```

  **C implementation:** [mongoc-client-pool.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-368)

  Source: [mongoc-client-pool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-57) · [LMX adapter: db.lm2:10907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10907)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e64899b4a4b0177).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Clients and command execution

| Arguments | Meaning and use |
| --- | --- |
| `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `db_name`, `uri`, `uri_string`, `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `command`, `pipeline` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Pool limit, application name, Server API version and client-driver metadata. A custom wait handler receives its user_data. |

- [`db\document\mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4883)

  **Call shape [`mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4883):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_append_metadata(input_client input_name input_version input_platform)
  ```

  **C implementation:** [mongoc-client.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2829)

  Source: [mongoc-client.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-284) · [LMX adapter: db.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4873) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4873)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_77f71c14baabf96e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L4979)

  **Upstream usage excerpt:**

  ```c
   * Do work. This example pings the database, prints the result as JSON and
   * performs an insert
   */
  command = BCON_NEW("ping", BCON_INT32(1));

  retval = mongoc_client_command_simple(client, "admin", command, NULL, &reply, &error);

  if (!retval) {
     fprintf(stderr, "%s\n", error.message);
     return EXIT_FAILURE;
  }

  str = bson_as_relaxed_extended_json(&reply, NULL);
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L4979):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_simple(input_client input_db_name input_command input_read_prefs input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1810)

  Source: [mongoc-client.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-124) · [LMX adapter: db.lm2:4959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4959) · [hello_mongoc.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fhello_mongoc.c&lang=en#line-83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be69ddee7d2a53ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L4930)

  **Call shape [`mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L4930):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_simple_with_server_id(input_client input_db_name input_command input_read_prefs input_server_id input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2144)

  Source: [mongoc-client.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-167) · [LMX adapter: db.lm2:4908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4908) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4908)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_22f8d41402805f24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5007)

  **Call shape [`mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5007):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2120)

  Source: [mongoc-client.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-158) · [LMX adapter: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4984) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4984)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_26fecfc3e1489905).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L10970)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:

  **Upstream usage excerpt:**

  ```c

     bson_destroy(&query);
     mongoc_cursor_destroy(cursor);
     mongoc_collection_destroy(collection);
     mongoc_uri_destroy(uri);
     mongoc_client_destroy(client);
     mongoc_cleanup();

     return EXIT_SUCCESS;
  }
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L10970):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_destroy(input_client)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_destroy --

  Destroys a mongoc_client_t and cleans up all resources associated
  with the client instance.

  is destroyed.

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [mongoc-client.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1201)

  Source: [mongoc-client.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1183) · [mongoc-client.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-176) · [LMX adapter: db.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10963)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_065302dec8ab4a95).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L5324)

  **Call shape [`mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L5324):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_server_description(input_client input_server_id)
  ```

  **C implementation:** [mongoc-client.c:2413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2413)

  Source: [mongoc-client.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-241) · [LMX adapter: db.lm2:5316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5316) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5316)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b2ebb18d8c513e1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L1828)

  **Call shape [`mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L1828):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_server_descriptions(input_client input_n)
  ```

  **C implementation:** [mongoc-client.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2428)

  Source: [mongoc-client.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-244) · [LMX adapter: db.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1820) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1820)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8be749c13db7248c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L9594)

  --------------------------------------------------------------------------

  **Result:** A mongoc_uri_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L9594):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_uri(input_client)
  ```

  <a id="worked-capi_a0315974fcd064d7"></a>
  **LMX example · `mongoc_client_get_uri`**

  Save the address returned by `mongoc_client_get_uri` and check it before accessing the data.

  ```lm2
  const: address :@db\document\mongo_c_driver\mongoc_uri_t db\document\mongo_c_driver\mongoc_client_get_uri(client)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_uri --

  Fetch the URI used for @client.

  </details>

  **C implementation:** [mongoc-client.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1254)

  Source: [mongoc-client.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1237) · [mongoc-client.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-118) · [LMX adapter: db.lm2:9585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9585)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a0315974fcd064d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L1207)

  **Call shape [`mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L1207):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new(input_uri_string)
  ```

  **C implementation:** [mongoc-client.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-950)

  Source: [mongoc-client.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-106) · [LMX adapter: db.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1202)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c2ce6cc9e2e68638).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L10404)

  **Upstream usage excerpt:**

  ```c
             "error message: %s\n",
             error.message);
     return EXIT_FAILURE;
  }

  client = mongoc_client_new_from_uri(uri);
  if (!client) {
     return EXIT_FAILURE;
  }

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L10404):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new_from_uri(input_uri)
  ```

  **C implementation:** [mongoc-client.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1052)

  Source: [mongoc-client.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-109) · [LMX adapter: db.lm2:10398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10398) · [example-client.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4cb794f0d0c295d8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5024)

  **Call shape [`mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5024):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_read_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2049)

  Source: [mongoc-client.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-132) · [LMX adapter: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4984) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4984)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5734ef157f547e4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5040)

  **Call shape [`mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5040):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_read_write_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2096)

  Source: [mongoc-client.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-149) · [LMX adapter: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4984) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4984)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1cb1326e4d8c1750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L10976)

  **Call shape [`mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L10976):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_reset(input_client)
  ```

  **C implementation:** [mongoc-client.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2689)

  Source: [mongoc-client.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-265) · [LMX adapter: db.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10963) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10963)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ed42a18fa574048).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L5112)

  **Call shape [`mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L5112):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_select_server(input_client input_for_writes input_prefs input_error)
  ```

  **C implementation:** [mongoc-client.c:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2453)

  Source: [mongoc-client.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-250) · [LMX adapter: db.lm2:5098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5098) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5098)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_35496dc14acfadf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4836)

  **Upstream usage excerpt:**

  ```c

  /*
   * Register the application name so we can track it in the profile logs
   * on the server. This can also be done from the URI (see other examples).
   */
  mongoc_client_set_appname(client, "connect-example");

  /*
   * Get a handle on the database "db_name" and collection "coll_name"
   */
  database = mongoc_client_get_database(client, "db_name");
  collection = mongoc_client_get_collection(client, "db_name", "coll_name");

  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4836):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_appname(input_client input_appname)
  ```

  **C implementation:** [mongoc-client.c:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2524)

  Source: [mongoc-client.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-259) · [LMX adapter: db.lm2:4828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4828) · [hello_mongoc.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fhello_mongoc.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_151693afdf48205e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L5219)

  **Call shape [`mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L5219):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_server_api(input_client input_api input_error)
  ```

  **C implementation:** [mongoc-client.c:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2737)

  Source: [mongoc-client.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-274) · [LMX adapter: db.lm2:5208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5208) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5208)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ef789e0031ba8b3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L5251)

  **Call shape [`mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L5251):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_ssl_opts(input_client input_opts)
  ```

  **C implementation:** [mongoc-client.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1006)

  Source: [mongoc-client.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-231) · [LMX adapter: db.lm2:5243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5243) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5243)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89df5aadd352de4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L5093)

  **Call shape [`mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L5093):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_usleep_impl(input_client input_usleep_func input_user_data)
  ```

  **C implementation:** [mongoc-util.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-util.c&lang=en#line-110)

  Source: [mongoc-sleep.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-sleep.h&lang=en#line-32) · [LMX adapter: db.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5084) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5084)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44408610d0d4e85e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L5159)

  **Call shape [`mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L5159):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_watch(input_client input_pipeline input_opts)
  ```

  **C implementation:** [mongoc-client.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2715)

  Source: [mongoc-client.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-262) · [LMX adapter: db.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5148) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5148)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d4d34cc37ad19d8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4954)

  **Call shape [`mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4954):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_write_command_with_opts(input_client input_db_name input_command input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2073)

  Source: [mongoc-client.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-141) · [LMX adapter: db.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4935) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4935)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6a1e14e4cd8469db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Servers, topology and identity

| Arguments | Meaning and use |
| --- | --- |
| `out`, `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opt_timer` | A credential-acquisition callback, its user data and token-service request settings. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | A server description or Server API setting; an array of descriptions has an element count, and strict enables strict API mode. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2288)

  Like `gcp_access_token_from_gcp_server`, but requests an identity token.

  **Result:** true Upon success
  false Otherwise. Sets an error via `error`

  **Call shape [`gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2288):**

  ```lm2
  db\document\mongo_c_driver\gcp_identity_token_from_gcp_server(input_out input_audience input_opt_timer input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre: `*out` must be in a non-owning state (e.g. uninitialized or zero-initialized).

  </details>

  **C implementation:** [service-gcp.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=en#line-220)

  Source: [service-gcp.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-132) · [LMX adapter: db.lm2:2275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2275) · [service-gcp.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-146) · [LMX adapter: db.lm2:2275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2275)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cf3e8302e9f9dd9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L9990)

  **Call shape [`mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L9990):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_copy(input_api)
  ```

  **C implementation:** [mongoc-server-api.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-58)

  Source: [mongoc-server-api.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-43) · [LMX adapter: db.lm2:9985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9985)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_296cd25ddfd44732).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L11301)

  **Call shape [`mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L11301):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_destroy(input_api)
  ```

  **C implementation:** [mongoc-server-api.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-75)

  Source: [mongoc-server-api.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-46) · [LMX adapter: db.lm2:11297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11297)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0809d448aa16ecf5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L9981)

  **Call shape [`mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L9981):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_strict(input_api)
  ```

  **C implementation:** [mongoc-server-api.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-106)

  Source: [mongoc-server-api.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-58) · [LMX adapter: db.lm2:9971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9971)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6dac54613cf2a04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L9967)

  **Call shape [`mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L9967):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_version(input_api)
  ```

  <a id="worked-capi_48788b4fbe8ce1e4"></a>
  **LMX example · `mongoc_server_api_get_version`**

  Collect the inputs of `mongoc_server_api_get_version` in one method description.

  ```lm2
  ReadMongocServerApiGetVersion:
      const: api :@db\document\mongo_c_driver\mongoc_server_api_t
      return: db\document\mongo_c_driver\mongoc_server_api_version_t
      run:
          return: db\document\mongo_c_driver\mongoc_server_api_get_version(api)
  ```

  Calling `run` yields a `mongoc_server_api_version_t` value that another method of the same input type can receive.

  **C implementation:** [mongoc-server-api.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-113)

  Source: [mongoc-server-api.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-61) · [LMX adapter: db.lm2:9962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9962)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_48788b4fbe8ce1e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L8033)

  **Call shape [`mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L8033):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_new(input_version)
  ```

  **C implementation:** [mongoc-server-api.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-45)

  Source: [mongoc-server-api.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-40) · [LMX adapter: db.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8028)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e4ad288e0b9ca3b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L7073)

  **Call shape [`mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L7073):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_strict(input_api input_strict)
  ```

  **C implementation:** [mongoc-server-api.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-85)

  Source: [mongoc-server-api.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-49) · [LMX adapter: db.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7067)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02c94b4cd864389d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L1365)

  **Call shape [`mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L1365):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_version_from_string(input_version input_out)
  ```

  **C implementation:** [mongoc-server-api.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-34)

  Source: [mongoc-server-api.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-37) · [LMX adapter: db.lm2:1358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1358)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3b09b486e3a42ac3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L8024)

  **Call shape [`mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L8024):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_version_to_string(input_version)
  ```

  **C implementation:** [mongoc-server-api.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-23)

  Source: [mongoc-server-api.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-34) · [LMX adapter: db.lm2:8019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8019)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_454606c6eae31695).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L10016)

  --------------------------------------------------------------------------

  **Result:** The compressor ID, or -1 if none was negotiated.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L10016):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_compressor_id(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_compressor_id --

  Get the compressor id if compression was negotiated.

  </details>

  **C implementation:** [mongoc-server-description.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-1096)

  Source: [mongoc-server-description.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-1082) · [mongoc-server-description.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-57) · [LMX adapter: db.lm2:10007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10007)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150e9a2c27339418).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L11312)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L11312):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_destroy(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_destroy --

  Destroy allocated resources within @description and free
  .

  </details>

  **C implementation:** [mongoc-server-description.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-170)

  Source: [mongoc-server-description.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-153) · [mongoc-server-description.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-33) · [LMX adapter: db.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11306)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6c47ccfffe14109a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L10048)

  --------------------------------------------------------------------------

  **Result:** A reference to a BSON document, owned by the server description.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L10048):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_hello_response(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_hello_response --

  Return this server's most recent "hello" command response.

  </details>

  **C implementation:** [mongoc-server-description.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-388)

  Source: [mongoc-server-description.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-374) · [mongoc-server-description.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-54) · [LMX adapter: db.lm2:10039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10039)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_34bf35f23fc9ef8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L10061)

  --------------------------------------------------------------------------

  **Result:** This server description's host, a const mongoc_host_list_t *.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L10061):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_host(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_host --

  Return a reference to the host associated with this server description.

  </details>

  **C implementation:** [mongoc-server-description.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-298)

  Source: [mongoc-server-description.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-284) · [mongoc-server-description.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-42) · [LMX adapter: db.lm2:10052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10052)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ad61c260c825085).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L10084)

  --------------------------------------------------------------------------

  **Result:** Server's id.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L10084):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_id(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_id --

  Get the id of this server.

  </details>

  **C implementation:** [mongoc-server-description.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-279)

  Source: [mongoc-server-description.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-265) · [mongoc-server-description.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-39) · [LMX adapter: db.lm2:10076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10076)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_294766b31bfe571c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L10026)

  **Call shape [`mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L10026):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_last_update_time(input_description)
  ```

  **C implementation:** [mongoc-server-description.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-304)

  Source: [mongoc-server-description.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-45) · [LMX adapter: db.lm2:10020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10020)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3b766214e3ba15ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L10072)

  -------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L10072):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_new_copy(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_new_copy --

  A copy of a server description that you must destroy, or NULL.

  -------------------------------------------------------------------------

  </details>

  **C implementation:** [mongoc-server-description.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-773)

  Source: [mongoc-server-description.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-763) · [mongoc-server-description.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-36) · [LMX adapter: db.lm2:10065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10065)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ddcb4be36e473f0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L10035)

  --------------------------------------------------------------------------

  **Result:** The server's round trip time in milliseconds.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L10035):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_round_trip_time(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_round_trip_time --

  Get the round trip time of this server, which is the client's
  measurement of the duration of a "hello" command.

  </details>

  **C implementation:** [mongoc-server-description.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-324)

  Source: [mongoc-server-description.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-309) · [mongoc-server-description.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-48) · [LMX adapter: db.lm2:10020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10020)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54f8429186d36130).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L10003)

  --------------------------------------------------------------------------

  **Result:** A string.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L10003):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_type(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_type --

  Get this server's type, one of the types defined in the Server
  Discovery And Monitoring Spec.

  </details>

  **C implementation:** [mongoc-server-description.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-344)

  Source: [mongoc-server-description.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-329) · [mongoc-server-description.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-51) · [LMX adapter: db.lm2:9995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9995)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9eb2cb95d69508e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L7851)

  **Call shape [`mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L7851):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_descriptions_destroy_all(input_sds input_n)
  ```

  **C implementation:** [mongoc-client.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2440)

  Source: [mongoc-client.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-247) · [LMX adapter: db.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7845)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eb4b30fd0dc41b91).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L8130)

  **Call shape [`mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L8130):**

  ```lm2
  db\document\mongo_c_driver\mongoc_ssl_opt_get_default()
  ```

  **C implementation:** [mongoc-ssl.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-ssl.c&lang=en#line-56)

  Source: [mongoc-ssl.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-ssl.h&lang=en#line-46) · [LMX adapter: db.lm2:8125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c019910c4288aa6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
