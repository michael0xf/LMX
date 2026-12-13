# Encryption and key management

Encryption and key management — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L932) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-encryption"></a>
## Encryption and key management

Client-side encryption requires a key vault, KMS providers and field-processing rules. Attach automatic encryption to a client; use a separate encryption object for explicit operations.

### Keys and the key vault

| Arguments | Meaning and use |
| --- | --- |
| `client_encryption`, `coll`, `db`, `client`, `pool` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `result`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `expiration` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `keyid`, `keyaltname`, `key_doc`, `kms_providers`, `keyaltnames`, `keyaltnames_count`, `masterkey`, `master_key` | A key ID/alternative names and KMS settings. A name array is accompanied by its element count; keyvault_client accesses the key vault. |

- [`db\document\mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3217)

  **Call shape [`mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3217):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_key_expiration(input_opts input_expiration)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-142)

  Source: [mongoc-client-side-encryption.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-85) · [LMX adapter: db.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3211)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1409c88f9d6255ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:85 (mongo_c_driver: mongoc_auto_encryption_opts_set_key_expiration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-85) · [LMX adapter: db.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3211)

- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L3206)

  **Call shape [`mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L3206):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_client(input_opts input_client)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-92)

  Source: [mongoc-client-side-encryption.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-70) · [LMX adapter: db.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3199) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3199)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_961dbe1ea7e9725f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:70 (mongo_c_driver: mongoc_auto_encryption_opts_set_keyvault_client)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-70) · [LMX adapter: db.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3199)

- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L3194)

  **Call shape [`mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L3194):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_client_pool(input_opts input_pool)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-102)

  Source: [mongoc-client-side-encryption.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-73) · [LMX adapter: db.lm2:3187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3187)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_587b0c93755fec0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:73 (mongo_c_driver: mongoc_auto_encryption_opts_set_keyvault_client_pool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-73) · [LMX adapter: db.lm2:3187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3187)

- [`db\document\mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L3090)

  **Call shape [`mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L3090):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_namespace(input_opts input_db input_coll)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-112)

  Source: [mongoc-client-side-encryption.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-77) · [LMX adapter: db.lm2:3082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3082)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c6138b95582fe70d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:77 (mongo_c_driver: mongoc_auto_encryption_opts_set_keyvault_namespace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-77) · [LMX adapter: db.lm2:3082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3082)

- [`db\document\mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L3160)

  **Call shape [`mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L3160):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_kms_providers(input_opts input_kms_providers)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-128)

  Source: [mongoc-client-side-encryption.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-82) · [LMX adapter: db.lm2:3153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3153) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3153)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_195432f3f872c0de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:82 (mongo_c_driver: mongoc_auto_encryption_opts_set_kms_providers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-82) · [LMX adapter: db.lm2:3153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3153)

- [`db\document\mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4559)

  **Call shape [`mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4559):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_add_key_alt_name(input_client_encryption input_keyid input_keyaltname input_key_doc input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1249) · [mongoc-client-side-encryption.c:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2873)

  Source: [mongoc-client-side-encryption.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-277) · [LMX adapter: db.lm2:4543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4543) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4543)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89f6a3a7bd4a8d16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:277 (mongo_c_driver: mongoc_client_encryption_add_key_alt_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-277) · [LMX adapter: db.lm2:4543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4543)

- [`db\document\mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L4479)

  **Call shape [`mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L4479):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_create_datakey(input_client_encryption input_kms_provider input_opts input_keyid input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1171) · [mongoc-client-side-encryption.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2538)

  Source: [mongoc-client-side-encryption.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-179) · [LMX adapter: db.lm2:4463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4463) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4463)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81c37c6594466009).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:179 (mongo_c_driver: mongoc_client_encryption_create_datakey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-179) · [LMX adapter: db.lm2:4463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4463)

- [`db\document\mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12035)

  **Call shape [`mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12035):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-372)

  Source: [mongoc-client-side-encryption.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-388) · [LMX adapter: db.lm2:12030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12030)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a087a2f77bbb17eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:388 (mongo_c_driver: mongoc_client_encryption_datakey_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-388) · [LMX adapter: db.lm2:12030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12030)

- [`db\document\mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9474)

  **Call shape [`mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9474):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-353)

  Source: [mongoc-client-side-encryption.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-385) · [LMX adapter: db.lm2:9469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9469)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b047cf00d16d1f0b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:385 (mongo_c_driver: mongoc_client_encryption_datakey_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-385) · [LMX adapter: db.lm2:9469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9469)

- [`db\document\mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L4057)

  **Call shape [`mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L4057):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_keyaltnames(input_opts input_keyaltnames input_keyaltnames_count)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-400)

  Source: [mongoc-client-side-encryption.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-395) · [LMX adapter: db.lm2:4048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4048)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_13612d2b27e8b929).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:395 (mongo_c_driver: mongoc_client_encryption_datakey_opts_set_keyaltnames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-395) · [LMX adapter: db.lm2:4048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4048)

- [`db\document\mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L4030)

  **Call shape [`mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L4030):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_keymaterial(input_opts input_data input_len)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-422)

  Source: [mongoc-client-side-encryption.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-400) · [LMX adapter: db.lm2:4021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4021)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_244fe358a2e3b241).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:400 (mongo_c_driver: mongoc_client_encryption_datakey_opts_set_keymaterial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-400) · [LMX adapter: db.lm2:4021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4021)

- [`db\document\mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L4043)

  **Call shape [`mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L4043):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_masterkey(input_opts input_masterkey)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-386)

  Source: [mongoc-client-side-encryption.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-391) · [LMX adapter: db.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4035) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4035)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bb5e4a745e5dd9c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:391 (mongo_c_driver: mongoc_client_encryption_datakey_opts_set_masterkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-391) · [LMX adapter: db.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4035)

- [`db\document\mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L4627)

  **Call shape [`mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L4627):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_delete_key(input_client_encryption input_keyid input_reply input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1208) · [mongoc-client-side-encryption.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2775)

  Source: [mongoc-client-side-encryption.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-194) · [LMX adapter: db.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4613) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4613)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_369660d8f823e420).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:194 (mongo_c_driver: mongoc_client_encryption_delete_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-194) · [LMX adapter: db.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4613)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L4080)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L4080):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_keyaltname(input_opts input_keyaltname)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-865)

  Source: [mongoc-client-side-encryption.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-327) · [LMX adapter: db.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4073)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d40e60c4a2dc679e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:327 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_keyaltname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-327) · [LMX adapter: db.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4073)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L4116)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L4116):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_keyid(input_opts input_keyid)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-851)

  Source: [mongoc-client-side-encryption.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-323) · [LMX adapter: db.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4108) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4108)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_848db7bd5989af38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:323 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_keyid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-323) · [LMX adapter: db.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4108)

- [`db\document\mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L4609)

  **Call shape [`mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L4609):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_get_key(input_client_encryption input_keyid input_key_doc input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1223) · [mongoc-client-side-encryption.c:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2805)

  Source: [mongoc-client-side-encryption.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-200) · [LMX adapter: db.lm2:4595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4595) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4595)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_db1fb21e5ba4d564).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:200 (mongo_c_driver: mongoc_client_encryption_get_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-200) · [LMX adapter: db.lm2:4595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4595)

- [`db\document\mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4458)

  **Call shape [`mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4458):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_get_key_by_alt_name(input_client_encryption input_keyaltname input_key_doc input_error)
  ```

  <a id="worked-capi_ac4f5d7492f5078f"></a>
  **LMX example · `mongoc_client_encryption_get_key_by_alt_name`**

  Record the answer from `mongoc_client_encryption_get_key_by_alt_name` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_client_encryption_get_key_by_alt_name(client_encryption keyaltname key_doc givenError)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1283) · [mongoc-client-side-encryption.c:3040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3040)

  Source: [mongoc-client-side-encryption.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-291) · [LMX adapter: db.lm2:4445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4445) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4445)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac4f5d7492f5078f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:291 (mongo_c_driver: mongoc_client_encryption_get_key_by_alt_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-291) · [LMX adapter: db.lm2:4445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4445)

- [`db\document\mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L4492)

  **Call shape [`mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L4492):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_get_keys(input_client_encryption input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1238) · [mongoc-client-side-encryption.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2851)

  Source: [mongoc-client-side-encryption.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-274) · [LMX adapter: db.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4484) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4484)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cafcb61f2ebaa27b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:274 (mongo_c_driver: mongoc_client_encryption_get_keys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-274) · [LMX adapter: db.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4484)

- [`db\document\mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L4440)

  **Call shape [`mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L4440):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_key_expiration(input_opts input_cache_expiration_ms)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-333)

  Source: [mongoc-client-side-encryption.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-159) · [LMX adapter: db.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4433)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_787a5835aaa05514).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:159 (mongo_c_driver: mongoc_client_encryption_opts_set_key_expiration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-159) · [LMX adapter: db.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4433)

- [`db\document\mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L4428)

  **Call shape [`mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L4428):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_keyvault_client(input_opts input_keyvault_client)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-274)

  Source: [mongoc-client-side-encryption.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-139) · [LMX adapter: db.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4421) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4421)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7acce6531fff7fbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:139 (mongo_c_driver: mongoc_client_encryption_opts_set_keyvault_client)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-139) · [LMX adapter: db.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4421)

- [`db\document\mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L4366)

  **Call shape [`mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L4366):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_keyvault_namespace(input_opts input_db input_coll)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-284)

  Source: [mongoc-client-side-encryption.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-143) · [LMX adapter: db.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4358)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7d04b603b5aac462).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:143 (mongo_c_driver: mongoc_client_encryption_opts_set_keyvault_namespace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-143) · [LMX adapter: db.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4358)

- [`db\document\mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L4405)

  **Call shape [`mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L4405):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_kms_providers(input_opts input_kms_providers)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-300)

  Source: [mongoc-client-side-encryption.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-148) · [LMX adapter: db.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4398) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4398)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd61c36e9c6f2498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:148 (mongo_c_driver: mongoc_client_encryption_opts_set_kms_providers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-148) · [LMX adapter: db.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4398)

- [`db\document\mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4571)

  **Call shape [`mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4571):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_remove_key_alt_name(input_client_encryption input_keyid input_keyaltname input_key_doc input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1266) · [mongoc-client-side-encryption.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2944)

  Source: [mongoc-client-side-encryption.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-284) · [LMX adapter: db.lm2:4543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4543) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4543)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec15f53774f13d28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:284 (mongo_c_driver: mongoc_client_encryption_remove_key_alt_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-284) · [LMX adapter: db.lm2:4543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4543)

- [`db\document\mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L4516)

  **Call shape [`mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L4516):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey(input_client_encryption input_filter input_provider input_master_key input_result input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1190) · [mongoc-client-side-encryption.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2616)

  Source: [mongoc-client-side-encryption.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-186) · [LMX adapter: db.lm2:4497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4497) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4497)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_300cce4d397775ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:186 (mongo_c_driver: mongoc_client_encryption_rewrap_many_datakey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-186) · [LMX adapter: db.lm2:4497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4497)

- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L12121)

  **Call shape [`mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L12121):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_destroy(input_result)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1076)

  Source: [mongoc-client-side-encryption.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-165) · [LMX adapter: db.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12116)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6a439bf52cf5041).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:165 (mongo_c_driver: mongoc_client_encryption_rewrap_many_datakey_result_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-165) · [LMX adapter: db.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12116)

- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L12112)

  **Call shape [`mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L12112):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result(input_result)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1088)

  Source: [mongoc-client-side-encryption.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-169) · [LMX adapter: db.lm2:12106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12106)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e0945f1caa7d4eab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:169 (mongo_c_driver: mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-169) · [LMX adapter: db.lm2:12106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12106)

- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L9542)

  **Call shape [`mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L9542):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1065)

  Source: [mongoc-client-side-encryption.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-162) · [LMX adapter: db.lm2:9537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9537)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_628eed20f3dd381a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:162 (mongo_c_driver: mongoc_client_encryption_rewrap_many_datakey_result_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-162) · [LMX adapter: db.lm2:9537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9537)

### Automatic field encryption

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool`, `database`, `enc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `kms_provider` | A key ID/alternative names and KMS settings. A name array is accompanied by its element count; keyvault_client accesses the key vault. |
| `schema_map`, `encrypted_fields_map`, `tls_opts`, `extra`, `in_options`, `opt_out_options`, `bypass_auto_encryption`, `bypass_query_analysis` | Encrypted-field schemas, TLS settings and additional options. bypass flags control automatic encryption and query analysis. |

- [`db\document\mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11904)

  **Call shape [`mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11904):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-76)

  Source: [mongoc-client-side-encryption.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-67) · [LMX adapter: db.lm2:11900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11900)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_57902e4af9a09ae3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:67 (mongo_c_driver: mongoc_auto_encryption_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-67) · [LMX adapter: db.lm2:11900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11900)

- [`db\document\mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9402)

  **Call shape [`mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9402):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-70)

  Source: [mongoc-client-side-encryption.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-64) · [LMX adapter: db.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9397)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38ce1b9eb161e600).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:64 (mongo_c_driver: mongoc_auto_encryption_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-64) · [LMX adapter: db.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9397)

- [`db\document\mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L3116)

  **Call shape [`mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L3116):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_bypass_auto_encryption(input_opts input_bypass_auto_encryption)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-201)

  Source: [mongoc-client-side-encryption.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-98) · [LMX adapter: db.lm2:3109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3109)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_526830772e70aa55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:98 (mongo_c_driver: mongoc_auto_encryption_opts_set_bypass_auto_encryption)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-98) · [LMX adapter: db.lm2:3109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3109)

- [`db\document\mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L3126)

  **Call shape [`mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L3126):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_bypass_query_analysis(input_opts input_bypass_query_analysis)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-210)

  Source: [mongoc-client-side-encryption.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-102) · [LMX adapter: db.lm2:3120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3120)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b17dcb16b04725d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:102 (mongo_c_driver: mongoc_auto_encryption_opts_set_bypass_query_analysis)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-102) · [LMX adapter: db.lm2:3120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3120)

- [`db\document\mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L3138)

  **Call shape [`mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L3138):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_encrypted_fields_map(input_opts input_encrypted_fields_map)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-187)

  Source: [mongoc-client-side-encryption.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-94) · [LMX adapter: db.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3131) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3131)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6a1da96a01eee6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:94 (mongo_c_driver: mongoc_auto_encryption_opts_set_encrypted_fields_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-94) · [LMX adapter: db.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3131)

- [`db\document\mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3149)

  **Call shape [`mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3149):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_extra(input_opts input_extra)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-219)

  Source: [mongoc-client-side-encryption.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-105) · [LMX adapter: db.lm2:3142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3142) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3142)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_122b96452fa82c11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:105 (mongo_c_driver: mongoc_auto_encryption_opts_set_extra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-105) · [LMX adapter: db.lm2:3142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3142)

- [`db\document\mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L3171)

  **Call shape [`mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L3171):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_schema_map(input_opts input_schema_map)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-173)

  Source: [mongoc-client-side-encryption.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-91) · [LMX adapter: db.lm2:3164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3164) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3164)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_28016dffcafafe9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:91 (mongo_c_driver: mongoc_auto_encryption_opts_set_schema_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-91) · [LMX adapter: db.lm2:3164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3164)

- [`db\document\mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L3182)

  **Call shape [`mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L3182):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_tls_opts(input_opts input_tls_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-163)

  Source: [mongoc-client-side-encryption.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-88) · [LMX adapter: db.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3175) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3175)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81af3e43f0e77ef4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:88 (mongo_c_driver: mongoc_auto_encryption_opts_set_tls_opts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-88) · [LMX adapter: db.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3175)

- [`db\document\mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5415)

  **Call shape [`mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5415):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_enable_auto_encryption(input_client input_opts input_error)
  ```

  <a id="worked-capi_6b595e79514f96e3"></a>
  **LMX example · `mongoc_client_enable_auto_encryption`**

  Record the answer from `mongoc_client_enable_auto_encryption` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_client_enable_auto_encryption(client opts givenError)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-client.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2721)

  Source: [mongoc-client.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-268) · [LMX adapter: db.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5404) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5404)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6b595e79514f96e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L4678)

  **Call shape [`mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L4678):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_create_encrypted_collection(input_enc input_database input_name input_in_options input_opt_out_options input_kms_provider input_opt_masterkey input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1374) · [mongoc-client-side-encryption.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3263)

  Source: [mongoc-client-side-encryption.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-408) · [LMX adapter: db.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4654) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4654)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ef973e4ae26f1a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:408 (mongo_c_driver: mongoc_client_encryption_create_encrypted_collection)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-408) · [LMX adapter: db.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4654)

- [`db\document\mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L4800)

  **Call shape [`mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L4800):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_enable_auto_encryption(input_pool input_opts input_error)
  ```

  **C implementation:** [mongoc-client-pool.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-658)

  Source: [mongoc-client-pool.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-77) · [LMX adapter: db.lm2:4790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4790) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4790)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d667c6e60fad2773).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Explicit encryption and decryption

| Arguments | Meaning and use |
| --- | --- |
| `client_encryption` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `value`, `ciphertext`, `expr`, `expr_out`, `algorithm`, `query_type`, `contention_factor` | Plaintext, ciphertext or a query expression. algorithm/query_type selects encryption behavior; expr_out receives the transformed expression. |
| `range_opts`, `str_min_query_length`, `str_max_query_length`, `case_sensitive`, `diacritic_sensitive`, `str_max_length`, `text_opts`, `string_opts` | Range/string-search settings: bounds, precision, sparsity and permitted lengths. Case and diacritic flags control string comparison. |

- [`db\document\mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L4590)

  **Call shape [`mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L4590):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_decrypt(input_client_encryption input_ciphertext input_value input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1350) · [mongoc-client-side-encryption.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3191)

  Source: [mongoc-client-side-encryption.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-311) · [LMX adapter: db.lm2:4576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4576) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4576)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8e4f5729326cd704).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:311 (mongo_c_driver: mongoc_client_encryption_decrypt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-311) · [LMX adapter: db.lm2:4576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4576)

- [`db\document\mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L4649)

  **Call shape [`mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L4649):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt(input_client_encryption input_value input_opts input_ciphertext input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1314) · [mongoc-client-side-encryption.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3081)

  Source: [mongoc-client-side-encryption.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-297) · [LMX adapter: db.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4632) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4632)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14a55b1d8a1b7552).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:297 (mongo_c_driver: mongoc_client_encryption_encrypt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-297) · [LMX adapter: db.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4632)

- [`db\document\mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L4538)

  **Call shape [`mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L4538):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_expression(input_client_encryption input_expr input_opts input_expr_out input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1332) · [mongoc-client-side-encryption.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3143)

  Source: [mongoc-client-side-encryption.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-304) · [LMX adapter: db.lm2:4521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4521) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4521)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_23ff1868c13bf948).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:304 (mongo_c_driver: mongoc_client_encryption_encrypt_expression)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-304) · [LMX adapter: db.lm2:4521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4521)

- [`db\document\mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12045)

  **Call shape [`mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12045):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-836)

  Source: [mongoc-client-side-encryption.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-320) · [LMX adapter: db.lm2:12040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12040)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e09c60fa00e05013).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:320 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-320) · [LMX adapter: db.lm2:12040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12040)

- [`db\document\mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9482)

  **Call shape [`mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9482):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-513)

  Source: [mongoc-client-side-encryption.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-317) · [LMX adapter: db.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9477)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2114bb912794b0ef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:317 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-317) · [LMX adapter: db.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9477)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L4069)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L4069):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_algorithm(input_opts input_algorithm)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-877)

  Source: [mongoc-client-side-encryption.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-331) · [LMX adapter: db.lm2:4062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4062)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fe4aa57bacc46a40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:331 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_algorithm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-331) · [LMX adapter: db.lm2:4062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4062)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L4103)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L4103):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_contention_factor(input_opts input_contention_factor)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-889)

  Source: [mongoc-client-side-encryption.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-335) · [LMX adapter: db.lm2:4096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4096)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_424c08e09d1ba476).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:335 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_contention_factor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-335) · [LMX adapter: db.lm2:4096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4096)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L4091)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L4091):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_query_type(input_opts input_query_type)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-900)

  Source: [mongoc-client-side-encryption.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-351) · [LMX adapter: db.lm2:4084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4084)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd92fbe6d1d6d107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:351 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_query_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-351) · [LMX adapter: db.lm2:4084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4084)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L4144)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L4144):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_range_opts(input_opts input_range_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-998)

  Source: [mongoc-client-side-encryption.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-381) · [LMX adapter: db.lm2:4136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_270e15b32785a199).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:381 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_range_opts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-381) · [LMX adapter: db.lm2:4136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4136)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L4131)

  -------------------------------------------------------------------------- Explicit Encryption String Options --------------------------------------------------------------------------

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L4131):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_string_opts(input_opts input_string_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1016)

  Source: [mongoc-client-side-encryption.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1011) · [mongoc-client-side-encryption.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-339) · [LMX adapter: db.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f87e0573f075002).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:339 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_string_opts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-339) · [LMX adapter: db.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4121)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_text_opts`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45f9ca57cc1b7e00)

  **Call form `mongoc_client_encryption_encrypt_opts_set_text_opts`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-799)

  Source: [mongoc-client-side-encryption.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-497) · [LMX description: databases_mongo_c_driver.lmx:1800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1800)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45f9ca57cc1b7e00).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:497 (mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_text_opts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-497) · [LMX description: databases_mongo_c_driver.lmx:1800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1800)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12055)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12055):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_destroy(input_range_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-820)

  Source: [mongoc-client-side-encryption.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-358) · [LMX adapter: db.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12050)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_12f83b732303edb6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:358 (mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-358) · [LMX adapter: db.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12050)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9492)

  -------------------------------------------------------------------------- Explicit Encryption Range Options --------------------------------------------------------------------------

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9492):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-915)

  Source: [mongoc-client-side-encryption.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-910) · [mongoc-client-side-encryption.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-355) · [LMX adapter: db.lm2:9485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9485)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_35113da66c0f1d7f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:355 (mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-355) · [LMX adapter: db.lm2:9485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9485)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L4192)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L4192):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_max(input_range_opts input_max)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-953)

  Source: [mongoc-client-side-encryption.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-373) · [LMX adapter: db.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4184) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4184)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a3868e0ae432f85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:373 (mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-373) · [LMX adapter: db.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4184)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L4204)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L4204):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_min(input_range_opts input_min)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-939)

  Source: [mongoc-client-side-encryption.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-369) · [LMX adapter: db.lm2:4196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4196) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4196)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_178e0bf8fd87c108).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:369 (mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-369) · [LMX adapter: db.lm2:4196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4196)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L4156)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L4156):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_precision(input_range_opts input_precision)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-967)

  Source: [mongoc-client-side-encryption.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-377) · [LMX adapter: db.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4149)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e598db16bb396b53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:377 (mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_precision)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-377) · [LMX adapter: db.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4149)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L4179)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L4179):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_sparsity(input_range_opts input_sparsity)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-930)

  Source: [mongoc-client-side-encryption.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-365) · [LMX adapter: db.lm2:4172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4172)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6223ea201b5f86cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:365 (mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_sparsity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-365) · [LMX adapter: db.lm2:4172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4172)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L4167)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L4167):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_trim_factor(input_range_opts input_trim_factor)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-921)

  Source: [mongoc-client-side-encryption.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-361) · [LMX adapter: db.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4160)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0e867ae8490cfc3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:361 (mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_trim_factor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-361) · [LMX adapter: db.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4160)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12065)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12065):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_destroy(input_topts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-661)

  Source: [mongoc-client-side-encryption.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-271) · [LMX adapter: db.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12060)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_536ddb4cf2d69f57).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:271 (mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-271) · [LMX adapter: db.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12060)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9500)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9500):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-655)

  Source: [mongoc-client-side-encryption.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-268) · [LMX adapter: db.lm2:9495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9495)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_694d086335d3724d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:268 (mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-268) · [LMX adapter: db.lm2:9495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9495)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4216)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4216):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive(input_opts input_case_sensitive)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1039)

  Source: [mongoc-client-side-encryption.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-343) · [LMX adapter: db.lm2:4209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4209)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3dbd93fd477d45bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:343 (mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_case_sensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-343) · [LMX adapter: db.lm2:4209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4209)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4227)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4227):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive(input_opts input_diacritic_sensitive)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1048)

  Source: [mongoc-client-side-encryption.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-347) · [LMX adapter: db.lm2:4220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4220)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_96f6e35751b28078).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:347 (mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-347) · [LMX adapter: db.lm2:4220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4220)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L4254)

  Setters for text opts

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L4254):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_prefix(input_opts input_popts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-622)

  Source: [mongoc-client-side-encryption.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-620) · [mongoc-client-side-encryption.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-253) · [LMX adapter: db.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4245)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e7536fed3737ae30).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:253 (mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-253) · [LMX adapter: db.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4245)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L4267)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L4267):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_substring(input_opts input_ssopts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-644)

  Source: [mongoc-client-side-encryption.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-263) · [LMX adapter: db.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4259)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_073f79e90119a034).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:263 (mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_substring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-263) · [LMX adapter: db.lm2:4259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4259)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L4240)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L4240):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_suffix(input_opts input_sopts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-633)

  Source: [mongoc-client-side-encryption.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-258) · [LMX adapter: db.lm2:4232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4232)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f277ce74cc300558).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:258 (mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_suffix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-258) · [LMX adapter: db.lm2:4232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4232)

- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12074)

  **Call shape [`mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12074):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_destroy(input_arg1)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-525)

  Source: [mongoc-client-side-encryption.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-215) · [LMX adapter: db.lm2:12070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12070) · [mongoc-client-side-encryption.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-525)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f4a9ec5a3e229d70).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:215 (mongo_c_driver: mongoc_client_encryption_encrypt_string_prefix_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-215) · [LMX adapter: db.lm2:12070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12070)

- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9508)

  **Call shape [`mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9508):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-519)

  Source: [mongoc-client-side-encryption.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-206) · [LMX adapter: db.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9503)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6f5ab3bee2103c0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:206 (mongo_c_driver: mongoc_client_encryption_encrypt_string_prefix_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-206) · [LMX adapter: db.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9503)

- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4280)

  **Call shape [`mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4280):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-531)

  Source: [mongoc-client-side-encryption.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-225) · [LMX adapter: db.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4272)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2877e6433ba87e24).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:225 (mongo_c_driver: mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-225) · [LMX adapter: db.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4272)

- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4292)

  **Call shape [`mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4292):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-540)

  Source: [mongoc-client-side-encryption.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-229) · [LMX adapter: db.lm2:4284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4284)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a578306c9d87546e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:229 (mongo_c_driver: mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-229) · [LMX adapter: db.lm2:4284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4284)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12083)

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12083):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_destroy(input_arg1)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-587)

  Source: [mongoc-client-side-encryption.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-221) · [LMX adapter: db.lm2:12079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12079) · [mongoc-client-side-encryption.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-587)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a5e26f763fe93182).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:221 (mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-221) · [LMX adapter: db.lm2:12079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12079)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9517)

  Substring opts

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9517):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-581)

  Source: [mongoc-client-side-encryption.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-579) · [mongoc-client-side-encryption.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-212) · [LMX adapter: db.lm2:9511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9511)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_78baec25eaf81e06).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:212 (mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-212) · [LMX adapter: db.lm2:9511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9511)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L4304)

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L4304):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length(input_opts input_str_max_length)
  ```

  <a id="worked-capi_7bdbb52acfa6f9ea"></a>
  **LMX example · `mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`**

  Call `mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length` only after a settings change.

  ```lm2
  if: settingsChanged
      db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length(opts str_max_length)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [mongoc-client-side-encryption.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-594)

  Source: [mongoc-client-side-encryption.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-241) · [LMX adapter: db.lm2:4297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4297)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7bdbb52acfa6f9ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:241 (mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-241) · [LMX adapter: db.lm2:4297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4297)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4316)

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4316):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-603)

  Source: [mongoc-client-side-encryption.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-245) · [LMX adapter: db.lm2:4308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4308)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_31ac4dc325d06158).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:245 (mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-245) · [LMX adapter: db.lm2:4308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4308)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4328)

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4328):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-612)

  Source: [mongoc-client-side-encryption.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-249) · [LMX adapter: db.lm2:4320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4320)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42578e086de3c277).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:249 (mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-249) · [LMX adapter: db.lm2:4320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4320)

- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12092)

  **Call shape [`mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12092):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_destroy(input_arg1)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-556)

  Source: [mongoc-client-side-encryption.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-218) · [LMX adapter: db.lm2:12088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12088) · [mongoc-client-side-encryption.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-556)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aea404f04c36a769).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:218 (mongo_c_driver: mongoc_client_encryption_encrypt_string_suffix_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-218) · [LMX adapter: db.lm2:12088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12088)

- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9526)

  Suffix opts

  **Call shape [`mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9526):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-550)

  Source: [mongoc-client-side-encryption.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-548) · [mongoc-client-side-encryption.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-209) · [LMX adapter: db.lm2:9520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9520)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1c58a9ea9913773).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:209 (mongo_c_driver: mongoc_client_encryption_encrypt_string_suffix_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-209) · [LMX adapter: db.lm2:9520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9520)

- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4341)

  **Call shape [`mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4341):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-562)

  Source: [mongoc-client-side-encryption.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-233) · [LMX adapter: db.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4333)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14b492fc86bc67b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:233 (mongo_c_driver: mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-233) · [LMX adapter: db.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4333)

- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4353)

  **Call shape [`mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4353):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-571)

  Source: [mongoc-client-side-encryption.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-237) · [LMX adapter: db.lm2:4345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4345)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ebe543cce5242b13).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:237 (mongo_c_driver: mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-237) · [LMX adapter: db.lm2:4345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4345)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_251e5bf103bd9b61)

  **Call form `mongoc_client_encryption_encrypt_text_opts_destroy`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-793)

  Source: [mongoc-client-side-encryption.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-493) · [LMX description: databases_mongo_c_driver.lmx:1828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1828)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_251e5bf103bd9b61).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:493 (mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-493) · [LMX description: databases_mongo_c_driver.lmx:1828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1828)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e4ea0c384a925ef)

  **Call form `mongoc_client_encryption_encrypt_text_opts_new`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-787)

  Source: [mongoc-client-side-encryption.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-489) · [LMX description: databases_mongo_c_driver.lmx:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e4ea0c384a925ef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:489 (mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-489) · [LMX description: databases_mongo_c_driver.lmx:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1829)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_79760b47de1ba220)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-806)

  Source: [mongoc-client-side-encryption.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-502) · [LMX description: databases_mongo_c_driver.lmx:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1830)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_79760b47de1ba220).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:502 (mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_case_sensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-502) · [LMX description: databases_mongo_c_driver.lmx:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1830)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eae5c74e339f711e)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-813)

  Source: [mongoc-client-side-encryption.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-506) · [LMX description: databases_mongo_c_driver.lmx:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1831)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eae5c74e339f711e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:506 (mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-506) · [LMX description: databases_mongo_c_driver.lmx:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1831)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_prefix`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150595cfb49429f9)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_prefix`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-763)

  Source: [mongoc-client-side-encryption.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-474) · [LMX description: databases_mongo_c_driver.lmx:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1832)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150595cfb49429f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:474 (mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-474) · [LMX description: databases_mongo_c_driver.lmx:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1832)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_substring`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cbd8f0858b600a66)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_substring`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-779)

  Source: [mongoc-client-side-encryption.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-484) · [LMX description: databases_mongo_c_driver.lmx:1833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1833)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cbd8f0858b600a66).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:484 (mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_substring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-484) · [LMX description: databases_mongo_c_driver.lmx:1833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1833)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_suffix`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d127e8697c2502f6)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_suffix`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-771)

  Source: [mongoc-client-side-encryption.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-479) · [LMX description: databases_mongo_c_driver.lmx:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1834)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d127e8697c2502f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:479 (mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_suffix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-479) · [LMX description: databases_mongo_c_driver.lmx:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1834)

- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3bf729e5c15e0c97)

  **Call form `mongoc_client_encryption_encrypt_text_prefix_opts_destroy`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-695)

  Source: [mongoc-client-side-encryption.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-435) · [LMX description: databases_mongo_c_driver.lmx:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1835) · [mongoc-client-side-encryption.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-695)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3bf729e5c15e0c97).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:435 (mongo_c_driver: mongoc_client_encryption_encrypt_text_prefix_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-435) · [LMX description: databases_mongo_c_driver.lmx:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1835)

- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_508eb32a2855d172)

  -------------------------------------------------------------------------- Deprecated "text" API wrappers. These forward to the "string" equivalents. --------------------------------------------------------------------------

  **Call form `mongoc_client_encryption_encrypt_text_prefix_opts_new`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-677)

  Source: [mongoc-client-side-encryption.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-672) · [mongoc-client-side-encryption.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-423) · [LMX description: databases_mongo_c_driver.lmx:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1836)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_508eb32a2855d172).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:423 (mongo_c_driver: mongoc_client_encryption_encrypt_text_prefix_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-423) · [LMX description: databases_mongo_c_driver.lmx:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1836)

- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0f4b67954e586ddc)

  **Call form `mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-714)

  Source: [mongoc-client-side-encryption.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-446) · [LMX description: databases_mongo_c_driver.lmx:1837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1837)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0f4b67954e586ddc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:446 (mongo_c_driver: mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-446) · [LMX description: databases_mongo_c_driver.lmx:1837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1837)

- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1d9d0a9e8e69f56e)

  **Call form `mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-721)

  Source: [mongoc-client-side-encryption.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-450) · [LMX description: databases_mongo_c_driver.lmx:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1838)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1d9d0a9e8e69f56e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:450 (mongo_c_driver: mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-450) · [LMX description: databases_mongo_c_driver.lmx:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1838)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cde65274a181458c)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_destroy`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-707)

  Source: [mongoc-client-side-encryption.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-442) · [LMX description: databases_mongo_c_driver.lmx:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1839) · [mongoc-client-side-encryption.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-707)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cde65274a181458c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:442 (mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-442) · [LMX description: databases_mongo_c_driver.lmx:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1839)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed7cae4f41e5a59)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_new`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-689)

  Source: [mongoc-client-side-encryption.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-431) · [LMX description: databases_mongo_c_driver.lmx:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1840)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed7cae4f41e5a59).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:431 (mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-431) · [LMX description: databases_mongo_c_driver.lmx:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1840)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bcc5bc4ded5a6580)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-742)

  Source: [mongoc-client-side-encryption.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-462) · [LMX description: databases_mongo_c_driver.lmx:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bcc5bc4ded5a6580).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:462 (mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-462) · [LMX description: databases_mongo_c_driver.lmx:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1841)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6a84daecb1c7856)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-749)

  Source: [mongoc-client-side-encryption.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-466) · [LMX description: databases_mongo_c_driver.lmx:1842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1842)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6a84daecb1c7856).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:466 (mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-466) · [LMX description: databases_mongo_c_driver.lmx:1842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1842)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c92c65cf382c9a15)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-756)

  Source: [mongoc-client-side-encryption.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-470) · [LMX description: databases_mongo_c_driver.lmx:1843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1843)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c92c65cf382c9a15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:470 (mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-470) · [LMX description: databases_mongo_c_driver.lmx:1843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1843)

- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7a7fcb2b0fa79edb)

  **Call form `mongoc_client_encryption_encrypt_text_suffix_opts_destroy`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-701)

  Source: [mongoc-client-side-encryption.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-439) · [LMX description: databases_mongo_c_driver.lmx:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1844) · [mongoc-client-side-encryption.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-701)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7a7fcb2b0fa79edb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:439 (mongo_c_driver: mongoc_client_encryption_encrypt_text_suffix_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-439) · [LMX description: databases_mongo_c_driver.lmx:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1844)

- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_36e2bbbaee0a5e90)

  **Call form `mongoc_client_encryption_encrypt_text_suffix_opts_new`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-683)

  Source: [mongoc-client-side-encryption.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-427) · [LMX description: databases_mongo_c_driver.lmx:1845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1845)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_36e2bbbaee0a5e90).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:427 (mongo_c_driver: mongoc_client_encryption_encrypt_text_suffix_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-427) · [LMX description: databases_mongo_c_driver.lmx:1845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1845)

- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45838d6580c18da0)

  **Call form `mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-728)

  Source: [mongoc-client-side-encryption.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-454) · [LMX description: databases_mongo_c_driver.lmx:1846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1846)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45838d6580c18da0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:454 (mongo_c_driver: mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-454) · [LMX description: databases_mongo_c_driver.lmx:1846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1846)

- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_669d38d6b9978504)

  **Call form `mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-735)

  Source: [mongoc-client-side-encryption.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-458) · [LMX description: databases_mongo_c_driver.lmx:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1847)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_669d38d6b9978504).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:458 (mongo_c_driver: mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-458) · [LMX description: databases_mongo_c_driver.lmx:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1847)

### Encryption context and options

| Arguments | Meaning and use |
| --- | --- |
| `client`, `client_encryption`, `enc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `tls_opts` | Encrypted-field schemas, TLS settings and additional options. bypass flags control automatic encryption and query analysis. |

- [`db\document\mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L12130)

  **Call shape [`mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L12130):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_destroy(input_client_encryption)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1308) · [mongoc-client-side-encryption.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2511)

  Source: [mongoc-client-side-encryption.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-176) · [LMX adapter: db.lm2:12126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b083bd735cac30f7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:176 (mongo_c_driver: mongoc_client_encryption_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-176) · [LMX adapter: db.lm2:12126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12126)

- [`db\document\mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L12140)

  **Call shape [`mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L12140):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_get_crypt_shared_version(input_enc)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:3472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3472)

  Source: [mongoc-client-side-encryption.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-405) · [LMX adapter: db.lm2:12135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12135)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42695f2b3c0c8887).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:405 (mongo_c_driver: mongoc_client_encryption_get_crypt_shared_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-405) · [LMX adapter: db.lm2:12135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12135)

- [`db\document\mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L4393)

  **Call shape [`mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L4393):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_new(input_opts input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1298) · [mongoc-client-side-encryption.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2445)

  Source: [mongoc-client-side-encryption.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-173) · [LMX adapter: db.lm2:4385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4385) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4385)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a50ed8b5430bd28d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:173 (mongo_c_driver: mongoc_client_encryption_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-173) · [LMX adapter: db.lm2:4385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4385)

- [`db\document\mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12101)

  **Call shape [`mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12101):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-260)

  Source: [mongoc-client-side-encryption.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-136) · [LMX adapter: db.lm2:12097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12097)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_317e33ac9fd02346).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:136 (mongo_c_driver: mongoc_client_encryption_opts_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-136) · [LMX adapter: db.lm2:12097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12097)

- [`db\document\mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9534)

  **Call shape [`mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9534):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-254)

  Source: [mongoc-client-side-encryption.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-133) · [LMX adapter: db.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9529)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c96899defe2a279b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:133 (mongo_c_driver: mongoc_client_encryption_opts_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-133) · [LMX adapter: db.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9529)

- [`db\document\mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L4416)

  **Call shape [`mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L4416):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_tls_opts(input_opts input_tls_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-313)

  Source: [mongoc-client-side-encryption.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-151) · [LMX adapter: db.lm2:4409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4409) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:4409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4409)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1bea4571014f9c9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:151 (mongo_c_driver: mongoc_client_encryption_opts_set_tls_opts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-151) · [LMX adapter: db.lm2:4409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4409)

- [`db\document\mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L10794)

  **Call shape [`mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L10794):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_crypt_shared_version(input_client)
  ```

  <a id="worked-capi_8d6a1c5e53fa01c8"></a>
  **LMX example · `mongoc_client_get_crypt_shared_version`**

  Save the address returned by `mongoc_client_get_crypt_shared_version` and check it before accessing the data.

  ```lm2
  const: @char: address := db\document\mongo_c_driver\mongoc_client_get_crypt_shared_version(client)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [mongoc-client-side-encryption.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3483)

  Source: [mongoc-client.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-271) · [LMX adapter: db.lm2:10788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10788) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:10788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10788)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8d6a1c5e53fa01c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
