# Collections, queries and indexes

Collections, queries and indexes — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L956) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-collections"></a>
## Collections, queries and indexes

Obtain a collection from a client or database. Queries select documents, update operations change them, and indexes support lookup. Protocol namespace descriptions support transmission of these commands.

### Creating and finding collections

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `database`, `db` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `pipeline` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `options`, `read_prefs` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `index_name`, `new_db`, `new_name`, `drop_target_before_rename`, `models`, `n_models` | An index name, new database/collection name or index-model array and its count. The rename flag controls an existing destination collection. |

- [`db\document\mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L12460)

  **Call shape [`mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L12460):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_copy(input_collection)
  ```

  **C implementation:** [mongoc-collection.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-266)

  Source: [mongoc-collection.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-51) · [LMX adapter: db.lm2:12454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12454) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:12454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fd7f67a20ae99302).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6125)

  **Call shape [`mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6125):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_create_indexes_with_opts(input_collection input_models input_n_models input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2563)

  Source: [mongoc-collection.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-115) · [LMX adapter: db.lm2:6106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6106) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:6106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6106)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2e7e22eab893f95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L12482)

  **Upstream usage excerpt:**

  ```c
        return EXIT_FAILURE;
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

  **Call shape [`mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L12482):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_destroy(input_collection)
  ```

  **C implementation:** [mongoc-collection.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-214)

  Source: [mongoc-collection.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-48) · [LMX adapter: db.lm2:12477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12477) · [example-client.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c0cd4e4a96e2dd26).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L5667)

  **Call shape [`mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L5667):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop(input_collection input_error)
  ```

  **C implementation:** [mongoc-collection.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-688)

  Source: [mongoc-collection.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-89) · [LMX adapter: db.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5658) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5658)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8588330d9e8f8fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L5544)

  **Call shape [`mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L5544):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_index(input_collection input_index_name input_error)
  ```

  **C implementation:** [mongoc-collection.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-858)

  Source: [mongoc-collection.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-95) · [LMX adapter: db.lm2:5533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5533) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5533)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_750f8a87e87ad38a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5563)

  **Call shape [`mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5563):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_index_with_opts(input_collection input_index_name input_opts input_error)
  ```

  **C implementation:** [mongoc-collection.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-867)

  Source: [mongoc-collection.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-98) · [LMX adapter: db.lm2:5549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5549) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5549)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3ace2abaf5f4cb55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5711)

  **Call shape [`mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5711):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_with_opts(input_collection input_opts input_error)
  ```

  **C implementation:** [mongoc-collection.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-786)

  Source: [mongoc-collection.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-92) · [LMX adapter: db.lm2:5699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5699) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5699)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f52463ee5c7e1ad7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5694)

  **Call shape [`mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5694):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_find_indexes_with_opts(input_collection input_opts)
  ```

  **C implementation:** [mongoc-collection.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1093)

  Source: [mongoc-collection.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-104) · [LMX adapter: db.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5685) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5685)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b82d4ce4786cab77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L12473)

  --------------------------------------------------------------------------

  **Result:** A string which should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L12473):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_name(input_collection)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_get_name --

  Returns the name of the collection, excluding the database name.

  </details>

  **C implementation:** [mongoc-collection.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2070)

  Source: [mongoc-collection.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2053) · [mongoc-collection.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-251) · [LMX adapter: db.lm2:12464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12464)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14466b09d72fa534).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11083)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11083):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_read_concern(input_collection)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_get_read_concern --

  Fetches the default read concern for the collection instance.

  </details>

  **C implementation:** [mongoc-collection.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1956)

  Source: [mongoc-collection.c:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1939) · [mongoc-collection.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-239) · [LMX adapter: db.lm2:11074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11074)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5885c6e619e25411).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11096)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_prefs_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11096):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_read_prefs(input_collection)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_get_read_prefs --

  Fetch the default read preferences for the collection.

  </details>

  **C implementation:** [mongoc-collection.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1900)

  Source: [mongoc-collection.c:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1883) · [mongoc-collection.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-233) · [LMX adapter: db.lm2:11087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11087)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_136eda23b76304a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11109)

  --------------------------------------------------------------------------

  **Result:** A mongoc_write_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11109):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_write_concern(input_collection)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_get_write_concern --

  Fetches the default write concern for the collection instance.

  </details>

  **C implementation:** [mongoc-collection.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2013)

  Source: [mongoc-collection.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1996) · [mongoc-collection.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-245) · [LMX adapter: db.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11100)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ba6dab70c4b3741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L5528)

  --------------------------------------------------------------------------

  **Result:** true on success; false on failure and @error is set.

  Side effects:

  **Call shape [`mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L5528):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_rename(input_collection input_new_db input_new_name input_drop_target_before_rename input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_rename --

  Rename the collection to @new_name.

  If @new_db is NULL, the same db will be used.

  If @drop_target_before_rename is true, then a collection named
  @new_name will be dropped before renaming @collection to
  @new_name.

  is set on failure.

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [mongoc-collection.c:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2101)

  Source: [mongoc-collection.c:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2078) · [mongoc-collection.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-195) · [LMX adapter: db.lm2:5512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5512)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c127ac709206c0e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5507)

  **Call shape [`mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5507):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_rename_with_opts(input_collection input_new_db input_new_name input_drop_target_before_rename input_opts input_error)
  ```

  **C implementation:** [mongoc-collection.c:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2112)

  Source: [mongoc-collection.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-202) · [LMX adapter: db.lm2:5490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5490) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5490)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfdabd16fd76989f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L6454)

  **Call shape [`mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L6454):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_aggregate(input_db input_pipeline input_opts input_read_prefs)
  ```

  **C implementation:** [mongoc-database.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-134)

  Source: [mongoc-database.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-60) · [LMX adapter: db.lm2:6440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6440) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6440)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c8dfb6b7dc1fd17e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data aggregation](https://en.wikipedia.org/wiki/Data_aggregation) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L6342)

  **Call shape [`mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L6342):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_create_collection(input_database input_name input_options input_error)
  ```

  **C implementation:** [mongoc-database.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-1173)

  Source: [mongoc-database.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-113) · [LMX adapter: db.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6328) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6328)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_571f663c3f157749).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6380)

  **Call shape [`mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6380):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_find_collections_with_opts(input_database input_opts)
  ```

  **C implementation:** [mongoc-database.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-680)

  Source: [mongoc-database.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-137) · [LMX adapter: db.lm2:6371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6371) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6371)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ccf32bd97d59620).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L6268)

  **Call shape [`mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L6268):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_collection(input_database input_name)
  ```

  **C implementation:** [mongoc-database.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-1214)

  Source: [mongoc-database.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-145) · [LMX adapter: db.lm2:6260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6260) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6260)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6a78f48cd47bb473).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6413)

  **Call shape [`mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6413):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_collection_names_with_opts(input_database input_opts input_error)
  ```

  **C implementation:** [mongoc-database.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-703)

  Source: [mongoc-database.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-141) · [LMX adapter: db.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6401) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6401)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_625d53ef0f618e9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L6308)

  mongoc_database_has_collection:

  **Result:** %true if @name exists, otherwise %false. @error may be set.

  **Call shape [`mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L6308):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_has_collection(input_database input_name input_error)
  ```

  <a id="worked-capi_1e8a8612928f6ae1"></a>
  **LMX example · `mongoc_database_has_collection`**

  Record the answer from `mongoc_database_has_collection` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_database_has_collection(database name givenError)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-database.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-635)

  Source: [mongoc-database.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-617) · [mongoc-database.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-110) · [LMX adapter: db.lm2:6294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6294)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e8a8612928f6ae1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Finding, counting and aggregating

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `coll` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `pipeline`, `filter`, `command` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L5606)

  **Call shape [`mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L5606):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_aggregate(input_collection input_flags input_pipeline input_opts input_read_prefs)
  ```

  **C implementation:** [mongoc-collection.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-282)

  Source: [mongoc-collection.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-41) · [LMX adapter: db.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5590) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5590)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7d8e01bb101c8e66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data aggregation](https://en.wikipedia.org/wiki/Data_aggregation) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L5909)

  **Call shape [`mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L5909):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_count_documents(input_coll input_filter input_opts input_read_prefs input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-600)

  Source: [mongoc-collection.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-261) · [LMX adapter: db.lm2:5889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5889) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5889)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8a90be440a19139).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5928)

  --------------------------------------------------------------------------

  **Result:** A newly allocated mongoc_cursor_t that should be freed with
  mongoc_cursor_destroy().

  The client used by mongoc_collection_t must be valid for the
  lifetime of the resulting mongoc_cursor_t.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Upstream usage excerpt:**

  ```c

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  collection = mongoc_client_get_collection(client, "test", collection_name);
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */

  while (mongoc_cursor_next(cursor, &doc)) {
     str = bson_as_canonical_extended_json(doc, NULL);
     fprintf(stdout, "%s\n", str);
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5928):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_find_with_opts(input_collection input_filter input_opts input_read_prefs)
  ```

  <a id="worked-capi_bdd1c714b8d57024"></a>
  **LMX example · `mongoc_collection_find_with_opts`**

  Save the address returned by `mongoc_collection_find_with_opts` and check it before accessing the data.

  ```lm2
  @db\document\mongo_c_driver\mongoc_cursor_t: address := db\document\mongo_c_driver\mongoc_collection_find_with_opts(collection filter opts read_prefs)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_find_with_opts --

  Create a cursor with a query filter. All other options are
  specified in a free-form BSON document.

  Parameters:

  </details>

  **C implementation:** [mongoc-collection.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-328)

  Source: [mongoc-collection.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-300) · [mongoc-collection.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-123) · [LMX adapter: db.lm2:5914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5914)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bdd1c714b8d57024).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5996)

  **Call shape [`mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5996):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_read_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-348)

  Source: [mongoc-collection.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-54) · [LMX adapter: db.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5959) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5959)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5be267366dcaa4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L1986)

  **Call shape [`mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L1986):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_watch(input_coll input_pipeline input_opts)
  ```

  **C implementation:** [mongoc-collection.c:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2529)

  Source: [mongoc-collection.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-257) · [LMX adapter: db.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1975) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc0f99ebb7520254).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Document changes and commands

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `coll` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `selector`, `command`, `update`, `document`, `documents`, `n_documents`, `replacement`, `keys` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs`, `write_concern`, `flags`, `read_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6056)

  **Call shape [`mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6056):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_command_simple(input_collection input_command input_read_prefs input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-450)

  Source: [mongoc-collection.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-82) · [LMX adapter: db.lm2:6038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6038) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:6038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6038)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_379a7666e9677e70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5980)

  **Call shape [`mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5980):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-419)

  Source: [mongoc-collection.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-74) · [LMX adapter: db.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5959) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5959)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f179eb750c3f18ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L5774)

  **Call shape [`mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L5774):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_delete_many(input_collection input_selector input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1857)

  Source: [mongoc-collection.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-191) · [LMX adapter: db.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5757) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5757)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4a7d53ae31706d30).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L5788)

  **Call shape [`mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L5788):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_delete_one(input_collection input_selector input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1831)

  Source: [mongoc-collection.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-187) · [LMX adapter: db.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5757) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5757)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_147e588cf5cb33f6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L6034)

  **Call shape [`mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L6034):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_estimated_document_count(input_coll input_opts input_read_prefs input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-484)

  Source: [mongoc-collection.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-269) · [LMX adapter: db.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6016) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6016)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0a424a2b5b91b7fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L5585)

  **Call shape [`mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L5585):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert(input_collection input_flags input_document input_write_concern input_error)
  ```

  **C implementation:** [mongoc-collection.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1129)

  Source: [mongoc-collection.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-129) · [LMX adapter: db.lm2:5568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5568) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5568)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c31a6b5f41419a5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L6149)

  --------------------------------------------------------------------------

  **Result:** true if successful; otherwise false and @error is set.

  If the write concern does not dictate checking the result of the
  insert, then true may be returned even though the document was
  not actually inserted on the MongoDB server or cluster.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L6149):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert_many(input_collection input_documents input_n_documents input_opts input_reply input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_insert_many --

  Insert documents into a MongoDB collection.

  Parameters:

  </details>

  **C implementation:** [mongoc-collection.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1276)

  Source: [mongoc-collection.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1250) · [mongoc-collection.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-140) · [LMX adapter: db.lm2:6130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f05639f94bd7562).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L5753)

  --------------------------------------------------------------------------

  **Result:** true if successful; otherwise false and @error is set.

  If the write concern does not dictate checking the result of the
  insert, then true may be returned even though the document was
  not actually inserted on the MongoDB server or cluster.

  --------------------------------------------------------------------------

  **Upstream usage excerpt:**

  ```c
  str = bson_as_relaxed_extended_json(&reply, NULL);
  printf("%s\n", str);

  insert = BCON_NEW("hello", BCON_UTF8("world"));

  if (!mongoc_collection_insert_one(collection, insert, NULL, NULL, &error)) {
     fprintf(stderr, "%s\n", error.message);
  }

  bson_destroy(insert);
  bson_destroy(&reply);
  bson_destroy(command);
  bson_free(str);
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L5753):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert_one(input_collection input_document input_opts input_reply input_error)
  ```

  <a id="worked-capi_53b6480514cd2f3c"></a>
  **LMX example · `mongoc_collection_insert_one`**

  Record the answer from `mongoc_collection_insert_one` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_collection_insert_one(collection document opts reply givenError)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_insert_one --

  Insert a document into a MongoDB collection.

  Parameters:

  </details>

  **C implementation:** [mongoc-collection.c:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1184)

  Source: [mongoc-collection.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1159) · [mongoc-collection.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-136) · [LMX adapter: db.lm2:5737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5737)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_53b6480514cd2f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L9955)

  **Call shape [`mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L9955):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_keys_to_index_string(input_keys)
  ```

  **C implementation:** [mongoc-collection.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-901)

  Source: [mongoc-collection.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-254) · [LMX adapter: db.lm2:9949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9949) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:9949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9949)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_106cb4dd1eae1d1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6011)

  **Call shape [`mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6011):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_read_write_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-394)

  Source: [mongoc-collection.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-66) · [LMX adapter: db.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5959) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5959)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b6b12792ce7f2cf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L5629)

  **Call shape [`mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L5629):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_remove(input_collection input_flags input_selector input_write_concern input_error)
  ```

  **C implementation:** [mongoc-collection.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1700)

  Source: [mongoc-collection.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-180) · [LMX adapter: db.lm2:5611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5611) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5611)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_019ba0aa544c5f7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L5812)

  **Call shape [`mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L5812):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_replace_one(input_collection input_selector input_replacement input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1654)

  Source: [mongoc-collection.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-172) · [LMX adapter: db.lm2:5793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5793) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5793)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0502345d9ecf6db6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6071)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6071):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_read_concern(input_collection input_read_concern)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_set_read_concern --

  Sets the default read concern for the collection instance.

  </details>

  **C implementation:** [mongoc-collection.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1981)

  Source: [mongoc-collection.c:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1964) · [mongoc-collection.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-242) · [LMX adapter: db.lm2:6061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6061)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4be05e724b7e5959).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6086)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6086):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_read_prefs(input_collection input_read_prefs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_set_read_prefs --

  Sets the default read preferences for the collection instance.

  </details>

  **C implementation:** [mongoc-collection.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1924)

  Source: [mongoc-collection.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1907) · [mongoc-collection.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-236) · [LMX adapter: db.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6076)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a8920181325acf9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6101)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6101):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_write_concern(input_collection input_write_concern)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_collection_set_write_concern --

  Sets the default write concern for the collection instance.

  </details>

  **C implementation:** [mongoc-collection.c:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2038)

  Source: [mongoc-collection.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2021) · [mongoc-collection.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-248) · [LMX adapter: db.lm2:6091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6091)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e2f71d6fc130c937).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L5653)

  **Call shape [`mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L5653):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update(input_collection input_flags input_selector input_update input_write_concern input_error)
  ```

  **C implementation:** [mongoc-collection.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1346)

  Source: [mongoc-collection.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-148) · [LMX adapter: db.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5634) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5634)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ea07ffe7656b5ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L5835)

  **Call shape [`mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L5835):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update_many(input_collection input_selector input_update input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1609)

  Source: [mongoc-collection.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-164) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5816) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5816)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c1ae6cf2719c4f49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L5851)

  **Call shape [`mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L5851):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update_one(input_collection input_selector input_update input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1564)

  Source: [mongoc-collection.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-156) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5816) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5816)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54d2ca4a5d5bc1db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5733)

  **Call shape [`mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5733):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_write_command_with_opts(input_collection input_command input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-collection.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-373)

  Source: [mongoc-collection.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-62) · [LMX adapter: db.lm2:5716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5716) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=en#line-33) · [LMX adapter: db.lm2:5716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5716)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_33acb8e83776ed9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Collection names in the protocol

| Arguments | Meaning and use |
| --- | --- |
| `rpc`, `self`, `client`, `collection`, `db` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `query`, `return_fields_selector`, `keys` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `full_collection_name`, `ns`, `model`, `number_to_return`, `number_to_skip` | The collection namespace in the protocol and a command model; number_to_skip/return specify the requested offset and batch size. |

- [`db\document\mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L2488)

  `mcd_nsinfo_append` adds `ns`. It is the callers responsibility to ensure duplicates are not inserted. Namespaces are assigned indexes in order of insertion, starting at 0. Returns the resulting non-negative index on success. Returns -1 on error.

  **Call shape [`mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L2488):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_append(input_self input_ns input_error)
  ```

  **C implementation:** [mcd-nsinfo.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-67)

  Source: [mcd-nsinfo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-33) · [LMX adapter: db.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2474) · [mcd-nsinfo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-37) · [LMX adapter: db.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2474)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11dd6b980bb010e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L9968)

  `mcd_nsinfo_as_document_sequence` returns a document sequence. Useful for constructing an OP_MSG Section with payloadType=1.

  **Call shape [`mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L9968):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_as_document_sequence(input_self)
  ```

  **C implementation:** [mcd-nsinfo.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-136)

  Source: [mcd-nsinfo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-48) · [LMX adapter: db.lm2:9960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9960) · [mcd-nsinfo.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-51) · [LMX adapter: db.lm2:9960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9960)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3308f9c0108fe50d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L12094)

  **Call shape [`mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L12094):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_destroy(input_self)
  ```

  **C implementation:** [mcd-nsinfo.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-47)

  Source: [mcd-nsinfo.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-31) · [LMX adapter: db.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12089)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f24b74c5159371bb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L1708)

  `mcd_nsinfo_find` returns the non-negative index if found. Returns -1 if not found.

  **Call shape [`mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L1708):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_find(input_self input_ns)
  ```

  **C implementation:** [mcd-nsinfo.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-103)

  Source: [mcd-nsinfo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-39) · [LMX adapter: db.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1699) · [mcd-nsinfo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-41) · [LMX adapter: db.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1699)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_293aca10b712cad6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L1268)

  `mcd_nsinfo_get_bson_size` returns the size of the BSON document { "ns": "<ns>" } Useful for checking whether a namespace can be added without exceeding a size limit.

  **Call shape [`mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L1268):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_get_bson_size(input_ns)
  ```

  **C implementation:** [mcd-nsinfo.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-123)

  Source: [mcd-nsinfo.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-43) · [LMX adapter: db.lm2:1261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1261) · [mcd-nsinfo.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-46) · [LMX adapter: db.lm2:1261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1261)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_95514dafe1643416).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L9600)

  **Call shape [`mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L9600):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_new()
  ```

  **C implementation:** [mcd-nsinfo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-39)

  Source: [mcd-nsinfo.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=en#line-28) · [LMX adapter: db.lm2:9595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9595)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0039d14144e7123b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9979)

  Get the OP_DELETE fullCollectionName field.

  **Call shape [`mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9979):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2412)

  Source: [mcd-rpc.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-679) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973) · [mcd-rpc.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-683) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dfd563d066c3b7c6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:683 (mongo_c_driver: mcd_rpc_op_delete_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-683) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

- [`db\document\mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2501)

  Set the OP_DELETE fullCollectionName field.

  **Call shape [`mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2501):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2436)

  Source: [mcd-rpc.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-697) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493) · [mcd-rpc.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-701) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c462d916907393e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:701 (mongo_c_driver: mcd_rpc_op_delete_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-701) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

- [`db\document\mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9985)

  Get the OP_GET_MORE fullCollectionName field.

  **Call shape [`mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9985):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_GET_MORE.

  </details>

  **C implementation:** [mcd-rpc.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2354)

  Source: [mcd-rpc.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-642) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973) · [mcd-rpc.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-646) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e8c4ad0149297feb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:646 (mongo_c_driver: mcd_rpc_op_get_more_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-646) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

- [`db\document\mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2508)

  Set the OP_GET_MORE fullCollectionName field.

  **Call shape [`mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2508):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_GET_MORE.

  </details>

  **C implementation:** [mcd-rpc.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2378)

  Source: [mcd-rpc.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-660) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493) · [mcd-rpc.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-664) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3879d3a0054a6f06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:664 (mongo_c_driver: mcd_rpc_op_get_more_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-664) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

- [`db\document\mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9991)

  Get the OP_INSERT fullCollectionName field.

  **Call shape [`mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9991):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2183)

  Source: [mcd-rpc.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-524) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973) · [mcd-rpc.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-528) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c77408985b61824).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:528 (mongo_c_driver: mcd_rpc_op_insert_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-528) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

- [`db\document\mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2515)

  Set the OP_INSERT fullCollectionName field.

  **Call shape [`mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2515):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2216)

  Source: [mcd-rpc.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-550) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493) · [mcd-rpc.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-554) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ef7d20b524abdcf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:554 (mongo_c_driver: mcd_rpc_op_insert_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-554) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

- [`db\document\mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L10145)

  Get the OP_QUERY flags field.

  **Call shape [`mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L10145):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2245)

  Source: [mcd-rpc.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-565) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079) · [mcd-rpc.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-569) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7766e991e4ec1ead).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:569 (mongo_c_driver: mcd_rpc_op_query_get_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-569) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079)

- [`db\document\mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9997)

  Get the OP_QUERY fullCollectionName field.

  **Call shape [`mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9997):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2253)

  Source: [mcd-rpc.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-571) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973) · [mcd-rpc.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-575) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_df657d0de1f5d564).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:575 (mongo_c_driver: mcd_rpc_op_query_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-575) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

- [`db\document\mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L10151)

  Get the OP_QUERY numberToReturn field.

  **Call shape [`mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L10151):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_number_to_return(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2269)

  Source: [mcd-rpc.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-583) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079) · [mcd-rpc.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-587) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7792a88b1c7a549a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:587 (mongo_c_driver: mcd_rpc_op_query_get_number_to_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-587) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079)

- [`db\document\mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L10157)

  Get the OP_QUERY numberToSkip field.

  **Call shape [`mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L10157):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_number_to_skip(input_rpc)
  ```

  <a id="worked-capi_39d3eb84ff82a0b4"></a>
  **LMX example · `mcd_rpc_op_query_get_number_to_skip`**

  Compare the result of `mcd_rpc_op_query_get_number_to_skip` with a threshold of 16, including the boundary.

  ```lm2
  int32_t: measured := db\document\mongo_c_driver\mcd_rpc_op_query_get_number_to_skip(rpc)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2261)

  Source: [mcd-rpc.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-577) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079) · [mcd-rpc.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-581) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_39d3eb84ff82a0b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:581 (mongo_c_driver: mcd_rpc_op_query_get_number_to_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-581) · [LMX adapter: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10079)

- [`db\document\mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L10051)

  Get the OP_QUERY query field.

  **Call shape [`mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L10051):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_query(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2277)

  Source: [mcd-rpc.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-589) · [LMX adapter: db.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10027) · [mcd-rpc.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-593) · [LMX adapter: db.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10027)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_55f15d9c1d4a0828).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:593 (mongo_c_driver: mcd_rpc_op_query_get_query)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-593) · [LMX adapter: db.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10027)

- [`db\document\mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L10057)

  Get the OP_QUERY returnFieldsSelector field.

  **Call shape [`mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L10057):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_return_fields_selector(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `NULL` if the field is not set.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2285)

  Source: [mcd-rpc.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-595) · [LMX adapter: db.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10027) · [mcd-rpc.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-601) · [LMX adapter: db.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10027)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6dca7e1f96cc5c2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:601 (mongo_c_driver: mcd_rpc_op_query_get_return_fields_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-601) · [LMX adapter: db.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10027)

- [`db\document\mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2682)

  Set the OP_QUERY flags field.

  **Call shape [`mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2682):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2293)

  Source: [mcd-rpc.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-603) · [LMX adapter: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2660) · [mcd-rpc.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-607) · [LMX adapter: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2660)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8cb5c4493e20b9b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:607 (mongo_c_driver: mcd_rpc_op_query_set_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-607) · [LMX adapter: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2660)

- [`db\document\mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2522)

  Set the OP_QUERY fullCollectionName field.

  **Call shape [`mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2522):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2302)

  Source: [mcd-rpc.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-609) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493) · [mcd-rpc.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-613) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d35c63e3e85decd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:613 (mongo_c_driver: mcd_rpc_op_query_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-613) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

- [`db\document\mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2732)

  Set the OP_QUERY numberToReturn field.

  **Call shape [`mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2732):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_number_to_return(input_rpc input_number_to_return)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2326)

  Source: [mcd-rpc.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-621) · [LMX adapter: db.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2717) · [mcd-rpc.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-625) · [LMX adapter: db.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2717)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_84b081522fe08a7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:625 (mongo_c_driver: mcd_rpc_op_query_set_number_to_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-625) · [LMX adapter: db.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2717)

- [`db\document\mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L2744)

  Set the OP_QUERY numberToSkip field.

  **Call shape [`mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L2744):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_number_to_skip(input_rpc input_number_to_skip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2317)

  Source: [mcd-rpc.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-615) · [LMX adapter: db.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2736) · [mcd-rpc.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-619) · [LMX adapter: db.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2736)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f9e6fd085bb0249).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:619 (mongo_c_driver: mcd_rpc_op_query_set_number_to_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-619) · [LMX adapter: db.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2736)

- [`db\document\mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L2558)

  Set the OP_QUERY query field.

  **Call shape [`mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L2558):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_query(input_rpc input_query)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2335)

  Source: [mcd-rpc.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-627) · [LMX adapter: db.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2550) · [mcd-rpc.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-631) · [LMX adapter: db.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2550)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e59abedf8179333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:631 (mongo_c_driver: mcd_rpc_op_query_set_query)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-631) · [LMX adapter: db.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2550)

- [`db\document\mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L2570)

  Set the OP_QUERY returnFieldsSelector field.

  **Call shape [`mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L2570):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_return_fields_selector(input_rpc input_return_fields_selector)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: `return_fields_selector` may be `NULL` to unset the field.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_QUERY.

  </details>

  **C implementation:** [mcd-rpc.c:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2344)

  Source: [mcd-rpc.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-633) · [LMX adapter: db.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2562) · [mcd-rpc.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-639) · [LMX adapter: db.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2562)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_93b150f35d970918).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:639 (mongo_c_driver: mcd_rpc_op_query_set_return_fields_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-639) · [LMX adapter: db.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2562)

- [`db\document\mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10003)

  Get the OP_UPDATE fullCollectionName field.

  **Call shape [`mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10003):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2103)

  Source: [mcd-rpc.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-469) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973) · [mcd-rpc.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-473) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9f71a58c7b69ddb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:473 (mongo_c_driver: mcd_rpc_op_update_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-473) · [LMX adapter: db.lm2:9973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9973)

- [`db\document\mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2529)

  Set the OP_UPDATE fullCollectionName field.

  **Call shape [`mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2529):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2135)

  Source: [mcd-rpc.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-493) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493) · [mcd-rpc.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-497) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fb933726aad8ee19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:497 (mongo_c_driver: mcd_rpc_op_update_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-497) · [LMX adapter: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2493)

- [`db\document\mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L5010)

  --------------------------------------------------------------------------

  **Result:** A newly allocated mongoc_collection_t that should be freed with
  mongoc_collection_destroy().

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Upstream usage excerpt:**

  ```c
  }

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  collection = mongoc_client_get_collection(client, "test", collection_name);
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */

  while (mongoc_cursor_next(cursor, &doc)) {
     str = bson_as_canonical_extended_json(doc, NULL);
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L5010):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_collection(input_client input_db input_collection)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_collection --

  This function returns a newly allocated collection structure.

  should be the name of the database, such as "test".
  should be the name of the collection such as "test".

  The above would result in the namespace "test.test".

  You should free this structure when you are done with it using
  mongoc_collection_destroy().

  </details>

  **C implementation:** [mongoc-client.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1430)

  Source: [mongoc-client.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1404) · [mongoc-client.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-193) · [LMX adapter: db.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b475af40113d07e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L12693)

  **Call shape [`mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L12693):**

  ```lm2
  db\document\mongo_c_driver\mongoc_index_model_destroy(input_model)
  ```

  **C implementation:** [mongoc-collection.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2552)

  Source: [mongoc-collection.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-112) · [LMX adapter: db.lm2:12689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12689)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1eab66b5cb25b881).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L9945)

  **Call shape [`mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L9945):**

  ```lm2
  db\document\mongo_c_driver\mongoc_index_model_new(input_keys input_opts)
  ```

  **C implementation:** [mongoc-collection.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2540)

  Source: [mongoc-collection.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=en#line-110) · [LMX adapter: db.lm2:9937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9937) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:9937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9937)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_921a5cdff5cc8b6e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
