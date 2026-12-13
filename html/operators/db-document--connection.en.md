# Clients, servers and connection options

Clients, servers and connection options — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L932) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-connection"></a>
## Clients, servers and connection options

A URI specifies addresses and connection options. Create a client or client pool from it; server descriptions expose the selected node and its properties.

### URIs and connection options

| Arguments | Meaning and use |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |

- [`db\document\mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L11652)

  **Call shape [`mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L11652):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_copy(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2782)

  Source: [mongoc-uri.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-96) · [LMX adapter: db.lm2:11646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11646) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d078dbf5fb014f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L12770)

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

  **Call shape [`mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L12770):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_destroy(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2757)

  Source: [mongoc-uri.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-99) · [LMX adapter: db.lm2:12765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12765) · [example-client.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3df85042f3978a77).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L11490)

  **Call shape [`mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L11490):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_appname(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2618)

  Source: [mongoc-uri.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-198) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9436187ef9989d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L11496)

  **Call shape [`mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L11496):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_auth_mechanism(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2156)

  Source: [mongoc-uri.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-207) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b512477c2ea7b9dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L11502)

  **Call shape [`mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L11502):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_auth_source(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2541)

  Source: [mongoc-uri.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-192) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9995ba44a4e32cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L11570)

  **Call shape [`mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L11570):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_compressors(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2673)

  Source: [mongoc-uri.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-126) · [LMX adapter: db.lm2:11564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11564) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_55b03820572c7367).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L11592)

  **Call shape [`mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L11592):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_hosts(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2125)

  Source: [mongoc-uri.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-111) · [LMX adapter: db.lm2:11586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11586) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_52a1fb48ab2be4d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L2179)

  **Call shape [`mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L2179):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_mechanism_properties(input_uri input_properties)
  ```

  **C implementation:** [mongoc-uri.c:2190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2190)

  Source: [mongoc-uri.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-213) · [LMX adapter: db.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2170) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2170)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_450736d418ac3d47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2138)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as bool, or 'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2138):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_bool(input_uri input_option input_fallback)
  ```

  <a id="worked-capi_ba3364b07a9d07c4"></a>
  **LMX example · `mongoc_uri_get_option_as_bool`**

  Record the answer from `mongoc_uri_get_option_as_bool` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_uri_get_option_as_bool(uri option fallback)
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

  Source: [mongoc-uri.c:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3318) · [mongoc-uri.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-159) · [LMX adapter: db.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ba3364b07a9d07c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2102)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as int32 (and not 0), or
  'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2102):**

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

  Source: [mongoc-uri.c:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2951) · [mongoc-uri.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-153) · [LMX adapter: db.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2089)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1c97562fcbd7e38b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2120)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as int64 or int32 (and not 0), or
  'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2120):**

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

  Source: [mongoc-uri.c:3165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3165) · [mongoc-uri.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-156) · [LMX adapter: db.lm2:2107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2107)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d0f3917436d16b99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L2084)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as utf8, or 'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L2084):**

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

  Source: [mongoc-uri.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3405) · [mongoc-uri.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-162) · [LMX adapter: db.lm2:2071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2071)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a907e5f1f5170d5c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L11582)

  **Call shape [`mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L11582):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_options(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2749)

  Source: [mongoc-uri.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-129) · [LMX adapter: db.lm2:11564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11564) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7bb1333b7b9cf71a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L11514)

  **Call shape [`mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L11514):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_password(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2476)

  Source: [mongoc-uri.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-132) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_65d3e51948e99c80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L11520)

  **Call shape [`mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L11520):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_replica_set(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2133)

  Source: [mongoc-uri.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-177) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_16e228ff3e773f8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L11532)

  **Call shape [`mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L11532):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_srv_hostname(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2717)

  Source: [mongoc-uri.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-114) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ad0ae2133b0b8a06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L11538)

  **Call shape [`mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L11538):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_srv_service_name(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2733)

  Source: [mongoc-uri.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-117) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_39134cc9562c7843).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L11544)

  **Call shape [`mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L11544):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_string(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2822)

  Source: [mongoc-uri.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-180) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d14208666be44af).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L11560)

  **Call shape [`mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L11560):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_tls(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2902)

  Source: [mongoc-uri.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-219) · [LMX adapter: db.lm2:11554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11554) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1c4a40beba2ea27c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L11550)

  **Call shape [`mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L11550):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_username(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2446)

  Source: [mongoc-uri.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-183) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bc79a88dcc098b35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L2066)

  **Call shape [`mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L2066):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_has_option(input_uri input_key)
  ```

  **C implementation:** [mongoc-uri.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-683)

  Source: [mongoc-uri.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-138) · [LMX adapter: db.lm2:2058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2058) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d325b4939ffc460).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L1224)

  **Call shape [`mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L1224):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new(input_uri_string)
  ```

  **C implementation:** [mongoc-uri.c:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2414)

  Source: [mongoc-uri.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-102) · [LMX adapter: db.lm2:1219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1219)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8f7de9759ebdccb0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L1474)

  **Call shape [`mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L1474):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new_for_host_port(input_hostname input_port)
  ```

  **C implementation:** [mongoc-uri.c:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2429)

  Source: [mongoc-uri.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-108) · [LMX adapter: db.lm2:1467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1467)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c0c35c7a88ecee8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L1180)

  **Call shape [`mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L1180):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_bool(input_key)
  ```

  **C implementation:** [mongoc-uri.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-708)

  Source: [mongoc-uri.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-147) · [LMX adapter: db.lm2:1175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e7b026ce21143a32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L1185)

  **Call shape [`mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L1185):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_int32(input_key)
  ```

  **C implementation:** [mongoc-uri.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-690)

  Source: [mongoc-uri.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-141) · [LMX adapter: db.lm2:1175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ca275019f6330c1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L1190)

  **Call shape [`mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L1190):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_int64(input_key)
  ```

  **C implementation:** [mongoc-uri.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-702)

  Source: [mongoc-uri.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-144) · [LMX adapter: db.lm2:1175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_85f7f4a6530d73cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L1195)

  **Call shape [`mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L1195):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_utf8(input_key)
  ```

  **C implementation:** [mongoc-uri.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-731)

  Source: [mongoc-uri.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-150) · [LMX adapter: db.lm2:1175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1b4665a4b53def7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L7734)

  **Call shape [`mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L7734):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_appname(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2627)

  Source: [mongoc-uri.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-201) · [LMX adapter: db.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7726) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_945a8dea5769f6ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L7741)

  **Call shape [`mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L7741):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_auth_mechanism(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2171)

  Source: [mongoc-uri.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-210) · [LMX adapter: db.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7726) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c2f9ad2edc3663be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L7748)

  **Call shape [`mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L7748):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_auth_source(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2594)

  Source: [mongoc-uri.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-195) · [LMX adapter: db.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7726) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a969a4ef23257c4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L7755)

  **Call shape [`mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L7755):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_compressors(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2645)

  Source: [mongoc-uri.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-204) · [LMX adapter: db.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7726) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4e6f4d556e23c1fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L7848)

  **Call shape [`mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L7848):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_mechanism_properties(input_uri input_properties)
  ```

  **C implementation:** [mongoc-uri.c:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2213)

  Source: [mongoc-uri.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-216) · [LMX adapter: db.lm2:7839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7839) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:7839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7839)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_23921da34b73d879).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L7834)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L7834):**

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

  Source: [mongoc-uri.c:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3351) · [mongoc-uri.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-171) · [LMX adapter: db.lm2:7821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7821)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_efa18e29127900a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L7798)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L7798):**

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

  Source: [mongoc-uri.c:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3004) · [mongoc-uri.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-165) · [LMX adapter: db.lm2:7785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7785)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_70eb292e2e4853ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L7816)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L7816):**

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

  Source: [mongoc-uri.c:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3208) · [mongoc-uri.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-168) · [LMX adapter: db.lm2:7803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7803)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e74fa116d9925d90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L7780)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L7780):**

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

  Source: [mongoc-uri.c:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-3438) · [mongoc-uri.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-174) · [LMX adapter: db.lm2:7767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7767)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f95090464bd1f5c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L7710)

  **Call shape [`mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L7710):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_password(input_uri input_password)
  ```

  **C implementation:** [mongoc-uri.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2484)

  Source: [mongoc-uri.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-135) · [LMX adapter: db.lm2:7702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7702) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f697f0bc29057865).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L7722)

  **Call shape [`mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L7722):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_username(input_uri input_username)
  ```

  **C implementation:** [mongoc-uri.c:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2454)

  Source: [mongoc-uri.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-186) · [LMX adapter: db.lm2:7714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7714) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_304315fbb9860df3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L1171)

  **Call shape [`mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L1171):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_unescape(input_escaped_string)
  ```

  **C implementation:** [mongoc-uri.c:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2830)

  Source: [mongoc-uri.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-222) · [LMX adapter: db.lm2:1166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1166)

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

- [`db\document\mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4706)

  **Call shape [`mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4706):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_append_metadata(input_pool input_name input_version input_platform)
  ```

  **C implementation:** [mongoc-client-pool.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-716)

  Source: [mongoc-client-pool.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-91) · [LMX adapter: db.lm2:4695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4695)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89aee5d3efe9f70a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L12163)

  **Call shape [`mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L12163):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_destroy(input_pool)
  ```

  **C implementation:** [mongoc-client-pool.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-236)

  Source: [mongoc-client-pool.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-48) · [LMX adapter: db.lm2:12159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12159)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bf07ef6233e83b77).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L4823)

  **Call shape [`mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L4823):**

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

  Source: [mongoc-client-pool.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-60) · [LMX adapter: db.lm2:4817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4817)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_973c7be0a802fbd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L11632)

  **Call shape [`mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L11632):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_new(input_uri)
  ```

  **C implementation:** [mongoc-client-pool.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-130)

  Source: [mongoc-client-pool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-42) · [LMX adapter: db.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11626) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_08577ad01fafe484).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L12150)

  **Call shape [`mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L12150):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_pop(input_pool)
  ```

  **C implementation:** [mongoc-client-pool.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-317)

  Source: [mongoc-client-pool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-51) · [LMX adapter: db.lm2:12145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12145)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f63dbe66ad09ad6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L4812)

  **Call shape [`mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L4812):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_push(input_pool input_client)
  ```

  **C implementation:** [mongoc-client-pool.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-443)

  Source: [mongoc-client-pool.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-54) · [LMX adapter: db.lm2:4805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4805) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4805)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4cca9255285057ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4690)

  **Call shape [`mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4690):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_appname(input_pool input_appname)
  ```

  **C implementation:** [mongoc-client-pool.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-644)

  Source: [mongoc-client-pool.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-74) · [LMX adapter: db.lm2:4683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4683)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a09bbfa8594770a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4746)

  **Call shape [`mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4746):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_server_api(input_pool input_api input_error)
  ```

  **C implementation:** [mongoc-client-pool.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-668)

  Source: [mongoc-client-pool.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-82) · [LMX adapter: db.lm2:4736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4736) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4736)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd6b4bec49a7caee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4758)

  **Call shape [`mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4758):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_ssl_opts(input_pool input_opts)
  ```

  **C implementation:** [mongoc-client-pool.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-78)

  Source: [mongoc-client-pool.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-64) · [LMX adapter: db.lm2:4751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4751)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_072c61ae7790f632).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L12155)

  **Call shape [`mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L12155):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_try_pop(input_pool)
  ```

  **C implementation:** [mongoc-client-pool.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-368)

  Source: [mongoc-client-pool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-57) · [LMX adapter: db.lm2:12145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12145)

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

- [`db\document\mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4984)

  **Call shape [`mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4984):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_append_metadata(input_client input_name input_version input_platform)
  ```

  **C implementation:** [mongoc-client.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2829)

  Source: [mongoc-client.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-284) · [LMX adapter: db.lm2:4972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4972) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4972)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_77f71c14baabf96e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L5082)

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

  **Call shape [`mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L5082):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_simple(input_client input_db_name input_command input_read_prefs input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1810)

  Source: [mongoc-client.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-124) · [LMX adapter: db.lm2:5062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5062) · [hello_mongoc.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fhello_mongoc.c&lang=en#line-83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be69ddee7d2a53ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L5032)

  **Call shape [`mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L5032):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_simple_with_server_id(input_client input_db_name input_command input_read_prefs input_server_id input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2144)

  Source: [mongoc-client.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-167) · [LMX adapter: db.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5010) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5010)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_22f8d41402805f24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5110)

  **Call shape [`mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5110):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2120)

  Source: [mongoc-client.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-158) · [LMX adapter: db.lm2:5087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5087) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5087)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_26fecfc3e1489905).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L12208)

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

  **Call shape [`mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L12208):**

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

  Source: [mongoc-client.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1183) · [mongoc-client.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-176) · [LMX adapter: db.lm2:12201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12201)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_065302dec8ab4a95).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L5428)

  **Call shape [`mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L5428):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_server_description(input_client input_server_id)
  ```

  **C implementation:** [mongoc-client.c:2413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2413)

  Source: [mongoc-client.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-241) · [LMX adapter: db.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5420) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5420)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b2ebb18d8c513e1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L1905)

  **Call shape [`mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L1905):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_server_descriptions(input_client input_n)
  ```

  **C implementation:** [mongoc-client.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2428)

  Source: [mongoc-client.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-244) · [LMX adapter: db.lm2:1897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1897) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:1897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1897)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8be749c13db7248c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L10832)

  --------------------------------------------------------------------------

  **Result:** A mongoc_uri_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L10832):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_uri(input_client)
  ```

  <a id="worked-capi_a0315974fcd064d7"></a>
  **LMX example · `mongoc_client_get_uri`**

  Save the address returned by `mongoc_client_get_uri` and check it before accessing the data.

  ```lm2
  const: @db\document\mongo_c_driver\mongoc_uri_t: address := db\document\mongo_c_driver\mongoc_client_get_uri(client)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_uri --

  Fetch the URI used for @client.

  </details>

  **C implementation:** [mongoc-client.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1254)

  Source: [mongoc-client.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1237) · [mongoc-client.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-118) · [LMX adapter: db.lm2:10823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10823)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a0315974fcd064d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L1215)

  **Call shape [`mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L1215):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new(input_uri_string)
  ```

  **C implementation:** [mongoc-client.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-950)

  Source: [mongoc-client.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-106) · [LMX adapter: db.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1210)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c2ce6cc9e2e68638).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L11642)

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

  **Call shape [`mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L11642):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new_from_uri(input_uri)
  ```

  **C implementation:** [mongoc-client.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1052)

  Source: [mongoc-client.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-109) · [LMX adapter: db.lm2:11636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11636) · [example-client.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4cb794f0d0c295d8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5127)

  **Call shape [`mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5127):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_read_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2049)

  Source: [mongoc-client.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-132) · [LMX adapter: db.lm2:5087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5087) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5087)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5734ef157f547e4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5143)

  **Call shape [`mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5143):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_read_write_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2096)

  Source: [mongoc-client.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-149) · [LMX adapter: db.lm2:5087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5087) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5087)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1cb1326e4d8c1750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L12214)

  **Call shape [`mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L12214):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_reset(input_client)
  ```

  **C implementation:** [mongoc-client.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2689)

  Source: [mongoc-client.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-265) · [LMX adapter: db.lm2:12201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12201) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:12201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12201)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ed42a18fa574048).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L5215)

  **Call shape [`mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L5215):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_select_server(input_client input_for_writes input_prefs input_error)
  ```

  **C implementation:** [mongoc-client.c:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2453)

  Source: [mongoc-client.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-250) · [LMX adapter: db.lm2:5201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5201) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5201)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_35496dc14acfadf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4934)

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

  **Call shape [`mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4934):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_appname(input_client input_appname)
  ```

  **C implementation:** [mongoc-client.c:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2524)

  Source: [mongoc-client.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-259) · [LMX adapter: db.lm2:4926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4926) · [hello_mongoc.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fhello_mongoc.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_151693afdf48205e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L5323)

  **Call shape [`mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L5323):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_server_api(input_client input_api input_error)
  ```

  **C implementation:** [mongoc-client.c:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2737)

  Source: [mongoc-client.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-274) · [LMX adapter: db.lm2:5312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5312) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5312)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ef789e0031ba8b3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L5355)

  **Call shape [`mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L5355):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_ssl_opts(input_client input_opts)
  ```

  **C implementation:** [mongoc-client.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1006)

  Source: [mongoc-client.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-231) · [LMX adapter: db.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5347) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5347)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89df5aadd352de4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L5196)

  **Call shape [`mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L5196):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_usleep_impl(input_client input_usleep_func input_user_data)
  ```

  **C implementation:** [mongoc-util.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-util.c&lang=en#line-110)

  Source: [mongoc-sleep.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-sleep.h&lang=en#line-32) · [LMX adapter: db.lm2:5187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5187) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5187)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44408610d0d4e85e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L5263)

  **Call shape [`mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L5263):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_watch(input_client input_pipeline input_opts)
  ```

  **C implementation:** [mongoc-client.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2715)

  Source: [mongoc-client.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-262) · [LMX adapter: db.lm2:5251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5251) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5251)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d4d34cc37ad19d8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5057)

  **Call shape [`mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5057):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_write_command_with_opts(input_client input_db_name input_command input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-client.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2073)

  Source: [mongoc-client.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-141) · [LMX adapter: db.lm2:5037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5037) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5037)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6a1e14e4cd8469db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Servers, topology and identity

| Arguments | Meaning and use |
| --- | --- |
| `out`, `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opt_timer` | A credential-acquisition callback, its user data and token-service request settings. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | A server description or Server API setting; an array of descriptions has an element count, and strict enables strict API mode. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2371)

  Like `gcp_access_token_from_gcp_server`, but requests an identity token.

  **Result:** true Upon success
  false Otherwise. Sets an error via `error`

  **Call shape [`gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2371):**

  ```lm2
  db\document\mongo_c_driver\gcp_identity_token_from_gcp_server(input_out input_audience input_opt_timer input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre: `*out` must be in a non-owning state (e.g. uninitialized or zero-initialized).

  </details>

  **C implementation:** [service-gcp.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=en#line-220)

  Source: [service-gcp.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-132) · [LMX adapter: db.lm2:2358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2358) · [service-gcp.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-146) · [LMX adapter: db.lm2:2358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2358)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cf3e8302e9f9dd9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L11228)

  **Call shape [`mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L11228):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_copy(input_api)
  ```

  **C implementation:** [mongoc-server-api.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-58)

  Source: [mongoc-server-api.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-43) · [LMX adapter: db.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11223)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_296cd25ddfd44732).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L12539)

  **Call shape [`mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L12539):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_destroy(input_api)
  ```

  **C implementation:** [mongoc-server-api.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-75)

  Source: [mongoc-server-api.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-46) · [LMX adapter: db.lm2:12535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12535)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0809d448aa16ecf5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L11219)

  **Call shape [`mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L11219):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_strict(input_api)
  ```

  **C implementation:** [mongoc-server-api.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-106)

  Source: [mongoc-server-api.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-58) · [LMX adapter: db.lm2:11209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11209)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6dac54613cf2a04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L11205)

  **Call shape [`mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L11205):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_version(input_api)
  ```

  <a id="worked-capi_48788b4fbe8ce1e4"></a>
  **LMX example · `mongoc_server_api_get_version`**

  Collect the inputs of `mongoc_server_api_get_version` in one method description.

  ```lm2
  ReadMongocServerApiGetVersion:
      const: @db\document\mongo_c_driver\mongoc_server_api_t: api
      return: db\document\mongo_c_driver\mongoc_server_api_version_t
      run:
          return: db\document\mongo_c_driver\mongoc_server_api_get_version(api)
  ```

  Calling `run` yields a `mongoc_server_api_version_t` value that another method of the same input type can receive.

  **C implementation:** [mongoc-server-api.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-113)

  Source: [mongoc-server-api.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-61) · [LMX adapter: db.lm2:11200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11200)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_48788b4fbe8ce1e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L9040)

  **Call shape [`mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L9040):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_new(input_version)
  ```

  **C implementation:** [mongoc-server-api.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-45)

  Source: [mongoc-server-api.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-40) · [LMX adapter: db.lm2:9035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9035)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e4ad288e0b9ca3b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L7203)

  **Call shape [`mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L7203):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_strict(input_api input_strict)
  ```

  **C implementation:** [mongoc-server-api.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-85)

  Source: [mongoc-server-api.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-49) · [LMX adapter: db.lm2:7197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7197)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02c94b4cd864389d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L1438)

  **Call shape [`mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L1438):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_version_from_string(input_version input_out)
  ```

  **C implementation:** [mongoc-server-api.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-34)

  Source: [mongoc-server-api.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-37) · [LMX adapter: db.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1431)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3b09b486e3a42ac3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L9031)

  **Call shape [`mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L9031):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_version_to_string(input_version)
  ```

  **C implementation:** [mongoc-server-api.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-23)

  Source: [mongoc-server-api.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-34) · [LMX adapter: db.lm2:9026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9026)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_454606c6eae31695).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L11254)

  --------------------------------------------------------------------------

  **Result:** The compressor ID, or -1 if none was negotiated.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L11254):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_compressor_id(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_compressor_id --

  Get the compressor id if compression was negotiated.

  </details>

  **C implementation:** [mongoc-server-description.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-1096)

  Source: [mongoc-server-description.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-1082) · [mongoc-server-description.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-57) · [LMX adapter: db.lm2:11245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11245)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150e9a2c27339418).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L12550)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L12550):**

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

  Source: [mongoc-server-description.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-153) · [mongoc-server-description.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-33) · [LMX adapter: db.lm2:12544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12544)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6c47ccfffe14109a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L11286)

  --------------------------------------------------------------------------

  **Result:** A reference to a BSON document, owned by the server description.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L11286):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_hello_response(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_hello_response --

  Return this server's most recent "hello" command response.

  </details>

  **C implementation:** [mongoc-server-description.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-388)

  Source: [mongoc-server-description.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-374) · [mongoc-server-description.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-54) · [LMX adapter: db.lm2:11277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11277)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_34bf35f23fc9ef8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L11299)

  --------------------------------------------------------------------------

  **Result:** This server description's host, a const mongoc_host_list_t *.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L11299):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_host(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_host --

  Return a reference to the host associated with this server description.

  </details>

  **C implementation:** [mongoc-server-description.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-298)

  Source: [mongoc-server-description.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-284) · [mongoc-server-description.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-42) · [LMX adapter: db.lm2:11290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11290)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ad61c260c825085).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L11322)

  --------------------------------------------------------------------------

  **Result:** Server's id.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L11322):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_id(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_server_description_id --

  Get the id of this server.

  </details>

  **C implementation:** [mongoc-server-description.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-279)

  Source: [mongoc-server-description.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-265) · [mongoc-server-description.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-39) · [LMX adapter: db.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11314)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_294766b31bfe571c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L11264)

  **Call shape [`mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L11264):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_last_update_time(input_description)
  ```

  **C implementation:** [mongoc-server-description.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-304)

  Source: [mongoc-server-description.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-45) · [LMX adapter: db.lm2:11258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11258)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3b766214e3ba15ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L11310)

  -------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L11310):**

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

  Source: [mongoc-server-description.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-763) · [mongoc-server-description.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-36) · [LMX adapter: db.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11303)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ddcb4be36e473f0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L11273)

  --------------------------------------------------------------------------

  **Result:** The server's round trip time in milliseconds.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L11273):**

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

  Source: [mongoc-server-description.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-309) · [mongoc-server-description.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-48) · [LMX adapter: db.lm2:11258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11258)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54f8429186d36130).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L11241)

  --------------------------------------------------------------------------

  **Result:** A string.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L11241):**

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

  Source: [mongoc-server-description.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=en#line-329) · [mongoc-server-description.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=en#line-51) · [LMX adapter: db.lm2:11233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11233)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9eb2cb95d69508e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L7987)

  **Call shape [`mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L7987):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_descriptions_destroy_all(input_sds input_n)
  ```

  **C implementation:** [mongoc-client.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2440)

  Source: [mongoc-client.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-247) · [LMX adapter: db.lm2:7981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7981)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eb4b30fd0dc41b91).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L9367)

  **Call shape [`mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L9367):**

  ```lm2
  db\document\mongo_c_driver\mongoc_ssl_opt_get_default()
  ```

  **C implementation:** [mongoc-ssl.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-ssl.c&lang=en#line-56)

  Source: [mongoc-ssl.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-ssl.h&lang=en#line-46) · [LMX adapter: db.lm2:9362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9362)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c019910c4288aa6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
