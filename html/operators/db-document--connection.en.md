# Clients, servers and connection options

Clients, servers and connection options — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L769) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-connection"></a>
## Clients, servers and connection options

A URI specifies addresses and connection options. Create a client or client pool from it; server descriptions expose the selected node and its properties.

### URIs and connection options

| Arguments | Meaning and use |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |

- [`db\document\mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L2773)

  **Call shape [`mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L2773):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_copy(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:96](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d078dbf5fb014f3c).

- [`db\document\mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L10533)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L10533):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_destroy(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:99](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L99) · [example-client.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/example-client.c#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3df85042f3978a77).

- [`db\document\mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L2660)

  **Call shape [`mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L2660):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_appname(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:198](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9436187ef9989d3).

- [`db\document\mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L2665)

  **Call shape [`mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L2665):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_auth_mechanism(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:207](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b512477c2ea7b9dd).

- [`db\document\mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L2670)

  **Call shape [`mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L2670):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_auth_source(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:192](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9995ba44a4e32cf).

- [`db\document\mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L2641)

  **Call shape [`mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L2641):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_compressors(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:126](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_55b03820572c7367).

- [`db\document\mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L2719)

  **Call shape [`mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L2719):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_hosts(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:111](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_52a1fb48ab2be4d1).

- [`db\document\mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L3744)

  **Call shape [`mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L3744):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_mechanism_properties(input_uri input_properties)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:213](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_450736d418ac3d47).

- [`db\document\mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L3824)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as bool, or 'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L3824):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_bool(input_uri input_option input_fallback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.c:3318](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.c#L3318) · [mongoc-uri.h:159](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ba3364b07a9d07c4).

- [`db\document\mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L3778)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as int32 (and not 0), or
  'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L3778):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_int32(input_uri input_option input_fallback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.c:2951](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.c#L2951) · [mongoc-uri.h:153](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1c97562fcbd7e38b).

- [`db\document\mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L3795)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as int64 or int32 (and not 0), or
  'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L3795):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_int64(input_uri input_option input_fallback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.c:3165](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.c#L3165) · [mongoc-uri.h:156](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d0f3917436d16b99).

- [`db\document\mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L3761)

  --------------------------------------------------------------------------

  **Result:** The value of 'option' if available as utf8, or 'fallback'.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L3761):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_utf8(input_uri input_option input_fallback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.c:3405](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.c#L3405) · [mongoc-uri.h:162](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a907e5f1f5170d5c).

- [`db\document\mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L2651)

  **Call shape [`mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L2651):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_options(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:129](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7bb1333b7b9cf71a).

- [`db\document\mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L2680)

  **Call shape [`mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L2680):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_password(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:132](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_65d3e51948e99c80).

- [`db\document\mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L2685)

  **Call shape [`mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L2685):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_replica_set(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:177](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_16e228ff3e773f8f).

- [`db\document\mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L2695)

  **Call shape [`mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L2695):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_srv_hostname(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:114](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ad0ae2133b0b8a06).

- [`db\document\mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L2700)

  **Call shape [`mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L2700):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_srv_service_name(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:117](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_39134cc9562c7843).

- [`db\document\mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L2705)

  **Call shape [`mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L2705):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_string(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:180](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d14208666be44af).

- [`db\document\mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L2632)

  **Call shape [`mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L2632):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_tls(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:219](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1c4a40beba2ea27c).

- [`db\document\mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L2710)

  **Call shape [`mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L2710):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_username(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:183](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bc79a88dcc098b35).

- [`db\document\mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L3807)

  **Call shape [`mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L3807):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_has_option(input_uri input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:138](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d325b4939ffc460).

- [`db\document\mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L999)

  **Call shape [`mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L999):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new(input_uri_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:102](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8f7de9759ebdccb0).

- [`db\document\mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L3261)

  **Call shape [`mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L3261):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new_for_host_port(input_hostname input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:108](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c0c35c7a88ecee8).

- [`db\document\mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L955)

  **Call shape [`mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L955):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_bool(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:147](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e7b026ce21143a32).

- [`db\document\mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L960)

  **Call shape [`mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L960):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_int32(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:141](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ca275019f6330c1c).

- [`db\document\mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L965)

  **Call shape [`mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L965):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_int64(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:144](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_85f7f4a6530d73cc).

- [`db\document\mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L970)

  **Call shape [`mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L970):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_utf8(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:150](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1b4665a4b53def7).

- [`db\document\mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L9038)

  **Call shape [`mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L9038):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_appname(input_uri input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:201](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_945a8dea5769f6ae).

- [`db\document\mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L9044)

  **Call shape [`mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L9044):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_auth_mechanism(input_uri input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:210](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c2f9ad2edc3663be).

- [`db\document\mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L9050)

  **Call shape [`mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L9050):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_auth_source(input_uri input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:195](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a969a4ef23257c4a).

- [`db\document\mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L9056)

  **Call shape [`mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L9056):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_compressors(input_uri input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:204](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4e6f4d556e23c1fd).

- [`db\document\mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L8942)

  **Call shape [`mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L8942):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_mechanism_properties(input_uri input_properties)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:216](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_23921da34b73d879).

- [`db\document\mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L9079)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L9079):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_bool(input_uri input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.c:3351](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.c#L3351) · [mongoc-uri.h:171](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_efa18e29127900a3).

- [`db\document\mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L8959)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L8959):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_int32(input_uri input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.c:3004](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.c#L3004) · [mongoc-uri.h:165](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_70eb292e2e4853ae).

- [`db\document\mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L8993)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L8993):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_int64(input_uri input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.c:3208](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.c#L3208) · [mongoc-uri.h:168](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e74fa116d9925d90).

- [`db\document\mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L8976)

  --------------------------------------------------------------------------

  **Result:** true on successfully setting the option, false on failure.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L8976):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_utf8(input_uri input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.c:3438](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.c#L3438) · [mongoc-uri.h:174](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f95090464bd1f5c1).

- [`db\document\mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L9016)

  **Call shape [`mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L9016):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_password(input_uri input_password)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:135](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f697f0bc29057865).

- [`db\document\mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L9027)

  **Call shape [`mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L9027):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_username(input_uri input_username)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:186](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_304315fbb9860df3).

- [`db\document\mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L946)

  **Call shape [`mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L946):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_unescape(input_escaped_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-uri.h:222](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b4d8d87ad0a39178).

### Client pools

| Arguments | Meaning and use |
| --- | --- |
| `pool`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `uri`, `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `opts` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Pool limit, application name, Server API version and client-driver metadata. A custom wait handler receives its user_data. |

- [`db\document\mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L6311)

  **Call shape [`mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L6311):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_append_metadata(input_pool input_name input_version input_platform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:91](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89aee5d3efe9f70a).

- [`db\document\mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L9945)

  **Call shape [`mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L9945):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_destroy(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bf07ef6233e83b77).

- [`db\document\mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L6383)

  **Call shape [`mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L6383):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_max_size(input_pool input_max_pool_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_973c7be0a802fbd5).

- [`db\document\mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L2755)

  **Call shape [`mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L2755):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_new(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:42](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_08577ad01fafe484).

- [`db\document\mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L9932)

  **Call shape [`mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L9932):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_pop(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f63dbe66ad09ad6d).

- [`db\document\mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L6422)

  **Call shape [`mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L6422):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_push(input_pool input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4cca9255285057ac).

- [`db\document\mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L6372)

  **Call shape [`mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L6372):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_appname(input_pool input_appname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:74](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a09bbfa8594770a9).

- [`db\document\mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L6360)

  **Call shape [`mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L6360):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_server_api(input_pool input_api input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:82](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd6b4bec49a7caee).

- [`db\document\mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L6334)

  **Call shape [`mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L6334):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_ssl_opts(input_pool input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:64](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_072c61ae7790f632).

- [`db\document\mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L9937)

  **Call shape [`mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L9937):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_try_pop(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client-pool.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e64899b4a4b0177).

### Clients and command execution

| Arguments | Meaning and use |
| --- | --- |
| `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `db_name`, `uri`, `uri_string`, `name` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `command`, `pipeline` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Pool limit, application name, Server API version and client-driver metadata. A custom wait handler receives its user_data. |

- [`db\document\mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L6618)

  **Call shape [`mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L6618):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_append_metadata(input_client input_name input_version input_platform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:284](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_77f71c14baabf96e).

- [`db\document\mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6602)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6602):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_simple(input_client input_db_name input_command input_read_prefs input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:124](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L124) · [hello_mongoc.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/hello_mongoc.c#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be69ddee7d2a53ef).

- [`db\document\mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L6729)

  **Call shape [`mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L6729):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_simple_with_server_id(input_client input_db_name input_command input_read_prefs input_server_id input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:167](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_22f8d41402805f24).

- [`db\document\mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6666)

  **Call shape [`mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6666):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:158](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_26fecfc3e1489905).

- [`db\document\mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L9986)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L9986):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_destroy(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1183](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1183) · [mongoc-client.h:176](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_065302dec8ab4a95).

- [`db\document\mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L6911)

  **Call shape [`mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L6911):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_server_description(input_client input_server_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:241](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b2ebb18d8c513e1b).

- [`db\document\mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L3578)

  **Call shape [`mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L3578):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_server_descriptions(input_client input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:244](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8be749c13db7248c).

- [`db\document\mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L2022)

  --------------------------------------------------------------------------

  **Result:** A mongoc_uri_t that should not be modified or freed.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L2022):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_uri(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.c:1237](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1237) · [mongoc-client.h:118](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a0315974fcd064d7).

- [`db\document\mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L990)

  **Call shape [`mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L990):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new(input_uri_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:106](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c2ce6cc9e2e68638).

- [`db\document\mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L2764)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L2764):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new_from_uri(input_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:109](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L109) · [example-client.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/example-client.c#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4cb794f0d0c295d8).

- [`db\document\mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6677)

  **Call shape [`mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6677):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_read_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:132](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5734ef157f547e4d).

- [`db\document\mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6688)

  **Call shape [`mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6688):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_read_write_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:149](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L149) · [mongoc-client.c:2099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client.c#L2099)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1cb1326e4d8c1750).

- [`db\document\mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L9991)

  **Call shape [`mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L9991):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_reset(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:265](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ed42a18fa574048).

- [`db\document\mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L6522)

  **Call shape [`mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L6522):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_select_server(input_client input_for_writes input_prefs input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:250](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_35496dc14acfadf1).

- [`db\document\mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L6794)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  **Call shape [`mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L6794):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_appname(input_client input_appname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:259](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L259) · [hello_mongoc.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/hello_mongoc.c#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_151693afdf48205e).

- [`db\document\mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L6756)

  **Call shape [`mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L6756):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_server_api(input_client input_api input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:274](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ef789e0031ba8b3f).

- [`db\document\mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L6853)

  **Call shape [`mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L6853):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_ssl_opts(input_client input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:231](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89df5aadd352de4c).

- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L6899)

  **Call shape [`mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L6899):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_usleep_impl(input_client input_usleep_func input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-sleep.h:32](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-sleep.h#L32) · [mongoc-sleep.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-sleep.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44408610d0d4e85e).

- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L6644)

  **Call shape [`mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L6644):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_watch(input_client input_pipeline input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:262](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d4d34cc37ad19d8c).

- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6873)

  **Call shape [`mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6873):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_write_command_with_opts(input_client input_db_name input_command input_opts input_reply input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:141](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6a1e14e4cd8469db).

### Servers, topology and identity

| Arguments | Meaning and use |
| --- | --- |
| `out`, `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opt_timer` | A credential-acquisition callback, its user data and token-service request settings. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | A server description or Server API setting; an array of descriptions has an element count, and strict enables strict API mode. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L4159)

  Like `gcp_access_token_from_gcp_server`, but requests an identity token.

  **Result:** true Upon success
  false Otherwise. Sets an error via `error`

  **Call shape [`gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L4159):**

  ```lm2
  db\document\mongo_c_driver\gcp_identity_token_from_gcp_server(input_out input_audience input_opt_timer input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [service-gcp.h:132](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L132) · [service-gcp.h:146](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cf3e8302e9f9dd9e).

- [`db\document\mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L2384)

  **Call shape [`mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L2384):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_copy(input_api)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-api.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-api.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_296cd25ddfd44732).

- [`db\document\mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L10303)

  **Call shape [`mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L10303):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_destroy(input_api)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-api.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-api.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0809d448aa16ecf5).

- [`db\document\mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L2366)

  **Call shape [`mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L2366):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_strict(input_api)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-api.h:58](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-api.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6dac54613cf2a04).

- [`db\document\mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L2375)

  **Call shape [`mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L2375):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_version(input_api)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-api.h:61](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-api.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_48788b4fbe8ce1e4).

- [`db\document\mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L2961)

  **Call shape [`mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L2961):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_new(input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-api.h:40](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-api.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e4ad288e0b9ca3b).

- [`db\document\mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L8463)

  **Call shape [`mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L8463):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_strict(input_api input_strict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-api.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-api.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02c94b4cd864389d).

- [`db\document\mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L3299)

  **Call shape [`mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L3299):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_version_from_string(input_version input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-api.h:37](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-api.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3b09b486e3a42ac3).

- [`db\document\mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L2952)

  **Call shape [`mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L2952):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_version_to_string(input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-api.h:34](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-api.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_454606c6eae31695).

- [`db\document\mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L2397)

  --------------------------------------------------------------------------

  **Result:** The compressor ID, or -1 if none was negotiated.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L2397):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_compressor_id(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.c:1082](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.c#L1082) · [mongoc-server-description.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150e9a2c27339418).

- [`db\document\mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L10314)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L10314):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_destroy(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.c:153](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.c#L153) · [mongoc-server-description.h:33](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6c47ccfffe14109a).

- [`db\document\mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L2426)

  --------------------------------------------------------------------------

  **Result:** A reference to a BSON document, owned by the server description.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L2426):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_hello_response(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.c:374](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.c#L374) · [mongoc-server-description.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_34bf35f23fc9ef8f).

- [`db\document\mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L2449)

  --------------------------------------------------------------------------

  **Result:** This server description's host, a const mongoc_host_list_t *.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L2449):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_host(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.c:284](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.c#L284) · [mongoc-server-description.h:42](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ad61c260c825085).

- [`db\document\mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L2460)

  --------------------------------------------------------------------------

  **Result:** Server's id.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L2460):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_id(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.c:265](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.c#L265) · [mongoc-server-description.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_294766b31bfe571c).

- [`db\document\mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L2406)

  **Call shape [`mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L2406):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_last_update_time(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3b766214e3ba15ef).

- [`db\document\mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L2470)

  -------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L2470):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_new_copy(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.c:763](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.c#L763) · [mongoc-server-description.h:36](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ddcb4be36e473f0).

- [`db\document\mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L2414)

  --------------------------------------------------------------------------

  **Result:** The server's round trip time in milliseconds.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L2414):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_round_trip_time(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.c:309](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.c#L309) · [mongoc-server-description.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54f8429186d36130).

- [`db\document\mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L2437)

  --------------------------------------------------------------------------

  **Result:** A string.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L2437):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_type(input_description)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-server-description.c:329](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.c#L329) · [mongoc-server-description.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-server-description.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9eb2cb95d69508e0).

- [`db\document\mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L9245)

  **Call shape [`mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L9245):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_descriptions_destroy_all(input_sds input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mongoc-client.h:247](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eb4b30fd0dc41b91).

- [`db\document\mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L9279)

  **Call shape [`mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L9279):**

  ```lm2
  db\document\mongo_c_driver\mongoc_ssl_opt_get_default()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mongoc-ssl.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-ssl.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c019910c4288aa6b).

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
