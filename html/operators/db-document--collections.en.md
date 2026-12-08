# Collections, queries and indexes

Collections, queries and indexes — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L959) | BSON document construction plus MongoDB client APIs. |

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

- [`db\document\mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L12559)

  **Call shape [`mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L12559):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_copy(input_collection)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-266)

  Source: [mongoc-collection.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L51) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fd7f67a20ae99302).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6673)

  **Call shape [`mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6673):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_create_indexes_with_opts(input_collection input_models input_n_models input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2563)

  Source: [mongoc-collection.h:115](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L115) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2e7e22eab893f95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L12581)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L12581):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_destroy(input_collection)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-214)

  Source: [mongoc-collection.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L48) · [example-client.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/example-client.c#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c0cd4e4a96e2dd26).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L6202)

  **Call shape [`mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L6202):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop(input_collection input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-688)

  Source: [mongoc-collection.h:89](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L89) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8588330d9e8f8fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L6078)

  **Call shape [`mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L6078):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_index(input_collection input_index_name input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-858)

  Source: [mongoc-collection.h:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L95) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_750f8a87e87ad38a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6097)

  **Call shape [`mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6097):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_index_with_opts(input_collection input_index_name input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-867)

  Source: [mongoc-collection.h:98](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L98) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3ace2abaf5f4cb55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6246)

  **Call shape [`mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6246):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_with_opts(input_collection input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-786)

  Source: [mongoc-collection.h:92](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L92) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f52463ee5c7e1ad7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6229)

  **Call shape [`mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6229):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_find_indexes_with_opts(input_collection input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1093)

  Source: [mongoc-collection.h:104](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L104) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b82d4ce4786cab77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L12572)

  --------------------------------------------------------------------------

  **Result:** A string which should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L12572):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_name(input_collection)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2070)

  Source: [mongoc-collection.c:2053](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L2053) · [mongoc-collection.h:251](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14466b09d72fa534).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11228)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11228):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_read_concern(input_collection)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1956)

  Source: [mongoc-collection.c:1939](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L1939) · [mongoc-collection.h:239](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5885c6e619e25411).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11241)

  --------------------------------------------------------------------------

  **Result:** A mongoc_read_prefs_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11241):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_read_prefs(input_collection)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1900)

  Source: [mongoc-collection.c:1883](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L1883) · [mongoc-collection.h:233](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_136eda23b76304a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11254)

  --------------------------------------------------------------------------

  **Result:** A mongoc_write_concern_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11254):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_write_concern(input_collection)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2013)

  Source: [mongoc-collection.c:1996](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L1996) · [mongoc-collection.h:245](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ba6dab70c4b3741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L6062)

  --------------------------------------------------------------------------

  **Result:** true on success; false on failure and @error is set.

  Side effects:

  **Call shape [`mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L6062):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_rename(input_collection input_new_db input_new_name input_drop_target_before_rename input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2101)

  Source: [mongoc-collection.c:2078](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L2078) · [mongoc-collection.h:195](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c127ac709206c0e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6040)

  **Call shape [`mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6040):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_rename_with_opts(input_collection input_new_db input_new_name input_drop_target_before_rename input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2112)

  Source: [mongoc-collection.h:202](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L202) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfdabd16fd76989f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L7005)

  **Call shape [`mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L7005):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_aggregate(input_db input_pipeline input_opts input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-134)

  Source: [mongoc-database.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L60) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c8dfb6b7dc1fd17e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data aggregation](https://en.wikipedia.org/wiki/Data_aggregation) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L6891)

  **Call shape [`mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L6891):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_create_collection(input_database input_name input_options input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-1173)

  Source: [mongoc-database.h:113](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L113) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_571f663c3f157749).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6929)

  **Call shape [`mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6929):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_find_collections_with_opts(input_database input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-680)

  Source: [mongoc-database.h:137](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L137) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ccf32bd97d59620).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L6815)

  **Call shape [`mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L6815):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_collection(input_database input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-1214)

  Source: [mongoc-database.h:145](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L145) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6a78f48cd47bb473).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6962)

  **Call shape [`mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6962):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_collection_names_with_opts(input_database input_opts input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-703)

  Source: [mongoc-database.h:141](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L141) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_625d53ef0f618e9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L6857)

  mongoc_database_has_collection:

  **Result:** %true if @name exists, otherwise %false. @error may be set.

  **Call shape [`mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L6857):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_has_collection(input_database input_name input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-database.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-635)

  Source: [mongoc-database.c:617](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L617) · [mongoc-database.h:110](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e8a8612928f6ae1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Finding, counting and aggregating

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `coll` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `pipeline`, `filter`, `command` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs`, `flags` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L6141)

  **Call shape [`mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L6141):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_aggregate(input_collection input_flags input_pipeline input_opts input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-282)

  Source: [mongoc-collection.h:41](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L41) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7d8e01bb101c8e66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data aggregation](https://en.wikipedia.org/wiki/Data_aggregation) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L6457)

  **Call shape [`mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L6457):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_count_documents(input_coll input_filter input_opts input_read_prefs input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-600)

  Source: [mongoc-collection.h:261](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L261) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8a90be440a19139).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6477)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6477):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_find_with_opts(input_collection input_filter input_opts input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-328)

  Source: [mongoc-collection.c:300](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L300) · [mongoc-collection.h:123](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bdd1c714b8d57024).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6544)

  **Call shape [`mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6544):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_read_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-348)

  Source: [mongoc-collection.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L54) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5be267366dcaa4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L2569)

  **Call shape [`mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L2569):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_watch(input_coll input_pipeline input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2529)

  Source: [mongoc-collection.h:257](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L257) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc0f99ebb7520254).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Document changes and commands

| Arguments | Meaning and use |
| --- | --- |
| `collection`, `coll` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `selector`, `command`, `update`, `document`, `documents`, `n_documents`, `replacement`, `keys` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs`, `write_concern`, `flags`, `read_concern` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6604)

  **Call shape [`mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6604):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_command_simple(input_collection input_command input_read_prefs input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-450)

  Source: [mongoc-collection.h:82](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L82) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_379a7666e9677e70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6528)

  **Call shape [`mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6528):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-419)

  Source: [mongoc-collection.h:74](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L74) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f179eb750c3f18ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L6312)

  **Call shape [`mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L6312):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_delete_many(input_collection input_selector input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1857)

  Source: [mongoc-collection.h:191](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L191) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4a7d53ae31706d30).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L6326)

  **Call shape [`mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L6326):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_delete_one(input_collection input_selector input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1831)

  Source: [mongoc-collection.h:187](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L187) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_147e588cf5cb33f6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L6582)

  **Call shape [`mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L6582):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_estimated_document_count(input_coll input_opts input_read_prefs input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-484)

  Source: [mongoc-collection.h:269](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L269) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0a424a2b5b91b7fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L6119)

  **Call shape [`mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L6119):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert(input_collection input_flags input_document input_write_concern input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1129)

  Source: [mongoc-collection.h:129](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L129) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c31a6b5f41419a5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L6697)

  --------------------------------------------------------------------------

  **Result:** true if successful; otherwise false and @error is set.

  If the write concern does not dictate checking the result of the
  insert, then true may be returned even though the document was
  not actually inserted on the MongoDB server or cluster.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L6697):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert_many(input_collection input_documents input_n_documents input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1276)

  Source: [mongoc-collection.c:1250](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L1250) · [mongoc-collection.h:140](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f05639f94bd7562).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L6290)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L6290):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert_one(input_collection input_document input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1184)

  Source: [mongoc-collection.c:1159](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L1159) · [mongoc-collection.h:136](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_53b6480514cd2f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L10159)

  **Call shape [`mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L10159):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_keys_to_index_string(input_keys)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-901)

  Source: [mongoc-collection.h:254](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L254) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_106cb4dd1eae1d1b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6559)

  **Call shape [`mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6559):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_read_write_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-394)

  Source: [mongoc-collection.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L66) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b6b12792ce7f2cf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L6163)

  **Call shape [`mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L6163):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_remove(input_collection input_flags input_selector input_write_concern input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1700)

  Source: [mongoc-collection.h:180](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L180) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_019ba0aa544c5f7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L6352)

  **Call shape [`mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L6352):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_replace_one(input_collection input_selector input_replacement input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1654)

  Source: [mongoc-collection.h:172](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L172) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0502345d9ecf6db6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6619)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6619):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_read_concern(input_collection input_read_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1981)

  Source: [mongoc-collection.c:1964](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L1964) · [mongoc-collection.h:242](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4be05e724b7e5959).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6634)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6634):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_read_prefs(input_collection input_read_prefs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1924)

  Source: [mongoc-collection.c:1907](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L1907) · [mongoc-collection.h:236](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a8920181325acf9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6649)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6649):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_write_concern(input_collection input_write_concern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2038)

  Source: [mongoc-collection.c:2021](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.c#L2021) · [mongoc-collection.h:248](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e2f71d6fc130c937).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L6188)

  **Call shape [`mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L6188):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update(input_collection input_flags input_selector input_update input_write_concern input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1346)

  Source: [mongoc-collection.h:148](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L148) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ea07ffe7656b5ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L6377)

  **Call shape [`mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L6377):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update_many(input_collection input_selector input_update input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1609)

  Source: [mongoc-collection.h:164](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L164) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c1ae6cf2719c4f49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L6393)

  **Call shape [`mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L6393):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update_one(input_collection input_selector input_update input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-1564)

  Source: [mongoc-collection.h:156](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L156) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54d2ca4a5d5bc1db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6269)

  **Call shape [`mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6269):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_write_command_with_opts(input_collection input_command input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-373)

  Source: [mongoc-collection.h:62](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L62) · [mongoc-collection-private.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-collection-private.h#L33)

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

- [`db\document\mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L3059)

  `mcd_nsinfo_append` adds `ns`. It is the callers responsibility to ensure duplicates are not inserted. Namespaces are assigned indexes in order of insertion, starting at 0. Returns the resulting non-negative index on success. Returns -1 on error.

  **Call shape [`mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L3059):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_append(input_self input_ns input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-nsinfo.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-67)

  Source: [mcd-nsinfo.h:33](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L33) · [mcd-nsinfo.h:37](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11dd6b980bb010e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L10171)

  `mcd_nsinfo_as_document_sequence` returns a document sequence. Useful for constructing an OP_MSG Section with payloadType=1.

  **Call shape [`mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L10171):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_as_document_sequence(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-nsinfo.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-136)

  Source: [mcd-nsinfo.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L48) · [mcd-nsinfo.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3308f9c0108fe50d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L12202)

  **Call shape [`mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L12202):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_destroy(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-nsinfo.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-47)

  Source: [mcd-nsinfo.h:31](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f24b74c5159371bb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L2297)

  `mcd_nsinfo_find` returns the non-negative index if found. Returns -1 if not found.

  **Call shape [`mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L2297):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_find(input_self input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-nsinfo.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-103)

  Source: [mcd-nsinfo.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L39) · [mcd-nsinfo.h:41](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_293aca10b712cad6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L1270)

  `mcd_nsinfo_get_bson_size` returns the size of the BSON document { "ns": "<ns>" } Useful for checking whether a namespace can be added without exceeding a size limit.

  **Call shape [`mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L1270):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_get_bson_size(input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-nsinfo.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-123)

  Source: [mcd-nsinfo.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L43) · [mcd-nsinfo.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_95514dafe1643416).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L9806)

  **Call shape [`mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L9806):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [mcd-nsinfo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=en#line-39)

  Source: [mcd-nsinfo.h:28](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-nsinfo.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0039d14144e7123b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10182)

  Get the OP_DELETE fullCollectionName field.

  **Call shape [`mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10182):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_get_full_collection_name(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2412)

  Source: [mcd-rpc.h:679](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L679) · [mcd-rpc.h:683](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dfd563d066c3b7c6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_delete_get_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L683)

- [`db\document\mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3072)

  Set the OP_DELETE fullCollectionName field.

  **Call shape [`mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3072):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2436)

  Source: [mcd-rpc.h:697](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L697) · [mcd-rpc.h:701](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c462d916907393e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_delete_set_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L701)

- [`db\document\mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10188)

  Get the OP_GET_MORE fullCollectionName field.

  **Call shape [`mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10188):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_get_full_collection_name(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2354)

  Source: [mcd-rpc.h:642](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L642) · [mcd-rpc.h:646](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L646)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e8c4ad0149297feb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_get_more_get_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L646)

- [`db\document\mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3079)

  Set the OP_GET_MORE fullCollectionName field.

  **Call shape [`mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3079):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2378)

  Source: [mcd-rpc.h:660](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L660) · [mcd-rpc.h:664](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L664)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3879d3a0054a6f06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_get_more_set_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L664)

- [`db\document\mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10194)

  Get the OP_INSERT fullCollectionName field.

  **Call shape [`mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10194):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_full_collection_name(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2183)

  Source: [mcd-rpc.h:524](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L524) · [mcd-rpc.h:528](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c77408985b61824).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_insert_get_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L528)

- [`db\document\mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3086)

  Set the OP_INSERT fullCollectionName field.

  **Call shape [`mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3086):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2216)

  Source: [mcd-rpc.h:550](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L550) · [mcd-rpc.h:554](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ef7d20b524abdcf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_insert_set_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L554)

- [`db\document\mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L10348)

  Get the OP_QUERY flags field.

  **Call shape [`mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L10348):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_flags(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2245)

  Source: [mcd-rpc.h:565](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L565) · [mcd-rpc.h:569](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7766e991e4ec1ead).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_get_flags](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L569)

- [`db\document\mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10200)

  Get the OP_QUERY fullCollectionName field.

  **Call shape [`mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10200):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_full_collection_name(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2253)

  Source: [mcd-rpc.h:571](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L571) · [mcd-rpc.h:575](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_df657d0de1f5d564).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_get_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L575)

- [`db\document\mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L10354)

  Get the OP_QUERY numberToReturn field.

  **Call shape [`mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L10354):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_number_to_return(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2269)

  Source: [mcd-rpc.h:583](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L583) · [mcd-rpc.h:587](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7792a88b1c7a549a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_get_number_to_return](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L587)

- [`db\document\mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L10360)

  Get the OP_QUERY numberToSkip field.

  **Call shape [`mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L10360):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_number_to_skip(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2261)

  Source: [mcd-rpc.h:577](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L577) · [mcd-rpc.h:581](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_39d3eb84ff82a0b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_get_number_to_skip](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L581)

- [`db\document\mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L10254)

  Get the OP_QUERY query field.

  **Call shape [`mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L10254):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_query(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2277)

  Source: [mcd-rpc.h:589](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L589) · [mcd-rpc.h:593](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_55f15d9c1d4a0828).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_get_query](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L593)

- [`db\document\mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L10260)

  Get the OP_QUERY returnFieldsSelector field.

  **Call shape [`mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L10260):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_return_fields_selector(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2285)

  Source: [mcd-rpc.h:595](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L595) · [mcd-rpc.h:601](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6dca7e1f96cc5c2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_get_return_fields_selector](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L601)

- [`db\document\mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L3252)

  Set the OP_QUERY flags field.

  **Call shape [`mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L3252):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_flags(input_rpc input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2293)

  Source: [mcd-rpc.h:603](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L603) · [mcd-rpc.h:607](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8cb5c4493e20b9b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_set_flags](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L607)

- [`db\document\mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3093)

  Set the OP_QUERY fullCollectionName field.

  **Call shape [`mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3093):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2302)

  Source: [mcd-rpc.h:609](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L609) · [mcd-rpc.h:613](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d35c63e3e85decd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_set_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L613)

- [`db\document\mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L3302)

  Set the OP_QUERY numberToReturn field.

  **Call shape [`mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L3302):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_number_to_return(input_rpc input_number_to_return)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2326)

  Source: [mcd-rpc.h:621](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L621) · [mcd-rpc.h:625](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_84b081522fe08a7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_set_number_to_return](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L625)

- [`db\document\mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L3314)

  Set the OP_QUERY numberToSkip field.

  **Call shape [`mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L3314):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_number_to_skip(input_rpc input_number_to_skip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2317)

  Source: [mcd-rpc.h:615](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L615) · [mcd-rpc.h:619](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f9e6fd085bb0249).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_set_number_to_skip](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L619)

- [`db\document\mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L3128)

  Set the OP_QUERY query field.

  **Call shape [`mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L3128):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_query(input_rpc input_query)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2335)

  Source: [mcd-rpc.h:627](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L627) · [mcd-rpc.h:631](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e59abedf8179333).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_set_query](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L631)

- [`db\document\mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L3140)

  Set the OP_QUERY returnFieldsSelector field.

  **Call shape [`mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L3140):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_return_fields_selector(input_rpc input_return_fields_selector)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2344)

  Source: [mcd-rpc.h:633](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L633) · [mcd-rpc.h:639](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_93b150f35d970918).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_query_set_return_fields_selector](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L639)

- [`db\document\mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10206)

  Get the OP_UPDATE fullCollectionName field.

  **Call shape [`mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L10206):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_full_collection_name(input_rpc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2103)

  Source: [mcd-rpc.h:469](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L469) · [mcd-rpc.h:473](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9f71a58c7b69ddb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_update_get_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L473)

- [`db\document\mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3100)

  Set the OP_UPDATE fullCollectionName field.

  **Call shape [`mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L3100):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mcd-rpc.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2135)

  Source: [mcd-rpc.h:493](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L493) · [mcd-rpc.h:497](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fb933726aad8ee19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver: mcd_rpc_op_update_set_full_collection_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L497)

- [`db\document\mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L5541)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L5541):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_collection(input_client input_db input_collection)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-client.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1430)

  Source: [mongoc-client.c:1404](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1404) · [mongoc-client.h:193](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b475af40113d07e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L12792)

  **Call shape [`mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L12792):**

  ```lm2
  db\document\mongo_c_driver\mongoc_index_model_destroy(input_model)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2552)

  Source: [mongoc-collection.h:112](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1eab66b5cb25b881).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L10149)

  **Call shape [`mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L10149):**

  ```lm2
  db\document\mongo_c_driver\mongoc_index_model_new(input_keys input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mongoc-collection.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=en#line-2540)

  Source: [mongoc-collection.h:110](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-collection.h#L110) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_921a5cdff5cc8b6e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
