# Encryption and key management

Encryption and key management — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db.document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | BSON document construction plus MongoDB client APIs. |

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

- [`db.document\mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3130)

  **Call shape [`mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3130):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_key_expiration(input_opts input_expiration)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-142)

  Source: [mongoc-client-side-encryption.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-85) · [LMX adapter: db.lm2:3124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3124)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1409c88f9d6255ac).

  <a id="reading-method-capi_1409c88f9d6255ac"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L3119)

  **Call shape [`mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L3119):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_client(input_opts input_client)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-92)

  Source: [mongoc-client-side-encryption.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-70) · [LMX adapter: db.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3112) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3112)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_961dbe1ea7e9725f).

  <a id="reading-method-capi_961dbe1ea7e9725f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L3107)

  **Call shape [`mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L3107):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_client_pool(input_opts input_pool)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-102)

  Source: [mongoc-client-side-encryption.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-73) · [LMX adapter: db.lm2:3100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3100)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_587b0c93755fec0a).

  <a id="reading-method-capi_587b0c93755fec0a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L3003)

  **Call shape [`mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L3003):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_namespace(input_opts input_db input_coll)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-112)

  Source: [mongoc-client-side-encryption.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-77) · [LMX adapter: db.lm2:2996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2996)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c6138b95582fe70d).

  <a id="reading-method-capi_c6138b95582fe70d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L3073)

  **Call shape [`mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L3073):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_kms_providers(input_opts input_kms_providers)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-128)

  Source: [mongoc-client-side-encryption.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-82) · [LMX adapter: db.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3066) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3066)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_195432f3f872c0de).

  <a id="reading-method-capi_195432f3f872c0de"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4463)

  **Call shape [`mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4463):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_add_key_alt_name(input_client_encryption input_keyid input_keyaltname input_key_doc input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1249) · [mongoc-client-side-encryption.c:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2873)

  Source: [mongoc-client-side-encryption.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-277) · [LMX adapter: db.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4447) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4447)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89f6a3a7bd4a8d16).

  <a id="reading-method-capi_89f6a3a7bd4a8d16"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L4383)

  **Call shape [`mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L4383):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_create_datakey(input_client_encryption input_kms_provider input_opts input_keyid input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1171) · [mongoc-client-side-encryption.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2538)

  Source: [mongoc-client-side-encryption.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-179) · [LMX adapter: db.lm2:4367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4367) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4367)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81c37c6594466009).

  <a id="reading-method-capi_81c37c6594466009"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10796)

  **Call shape [`mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10796):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-372)

  Source: [mongoc-client-side-encryption.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-388) · [LMX adapter: db.lm2:10791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10791)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a087a2f77bbb17eb).

  <a id="reading-method-capi_a087a2f77bbb17eb"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8236)

  **Call shape [`mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8236):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-353)

  Source: [mongoc-client-side-encryption.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-385) · [LMX adapter: db.lm2:8231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8231)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b047cf00d16d1f0b).

  <a id="reading-method-capi_b047cf00d16d1f0b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L3962)

  **Call shape [`mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L3962):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_keyaltnames(input_opts input_keyaltnames input_keyaltnames_count)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-400)

  Source: [mongoc-client-side-encryption.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-395) · [LMX adapter: db.lm2:3953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3953)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_13612d2b27e8b929).

  <a id="reading-method-capi_13612d2b27e8b929"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L3935)

  **Call shape [`mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L3935):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_keymaterial(input_opts input_data input_len)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-422)

  Source: [mongoc-client-side-encryption.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-400) · [LMX adapter: db.lm2:3926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3926)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_244fe358a2e3b241).

  <a id="reading-method-capi_244fe358a2e3b241"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L3948)

  **Call shape [`mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L3948):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_masterkey(input_opts input_masterkey)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-386)

  Source: [mongoc-client-side-encryption.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-391) · [LMX adapter: db.lm2:3940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3940) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3940)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bb5e4a745e5dd9c9).

  <a id="reading-method-capi_bb5e4a745e5dd9c9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L4531)

  **Call shape [`mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L4531):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_delete_key(input_client_encryption input_keyid input_reply input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1208) · [mongoc-client-side-encryption.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2775)

  Source: [mongoc-client-side-encryption.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-194) · [LMX adapter: db.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4517) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4517)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_369660d8f823e420).

  <a id="reading-method-capi_369660d8f823e420"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L3985)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L3985):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_keyaltname(input_opts input_keyaltname)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-865)

  Source: [mongoc-client-side-encryption.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-327) · [LMX adapter: db.lm2:3978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3978)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d40e60c4a2dc679e).

  <a id="reading-method-capi_d40e60c4a2dc679e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L4021)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L4021):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_keyid(input_opts input_keyid)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-851)

  Source: [mongoc-client-side-encryption.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-323) · [LMX adapter: db.lm2:4013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4013) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4013)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_848db7bd5989af38).

  <a id="reading-method-capi_848db7bd5989af38"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L4513)

  **Call shape [`mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L4513):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_get_key(input_client_encryption input_keyid input_key_doc input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1223) · [mongoc-client-side-encryption.c:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2805)

  Source: [mongoc-client-side-encryption.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-200) · [LMX adapter: db.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4499) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4499)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_db1fb21e5ba4d564).

  <a id="reading-method-capi_db1fb21e5ba4d564"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4362)

  **Call shape [`mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4362):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_get_key_by_alt_name(input_client_encryption input_keyaltname input_key_doc input_error)
  ```

  <a id="worked-capi_ac4f5d7492f5078f"></a>
  **LMX example · `mongoc_client_encryption_get_key_by_alt_name`**

  Record the answer from `mongoc_client_encryption_get_key_by_alt_name` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_client_encryption_get_key_by_alt_name(client_encryption keyaltname key_doc givenError)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1283) · [mongoc-client-side-encryption.c:3040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3040)

  Source: [mongoc-client-side-encryption.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-291) · [LMX adapter: db.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4349) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4349)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac4f5d7492f5078f).

  <a id="reading-method-capi_ac4f5d7492f5078f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L4396)

  **Call shape [`mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L4396):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_get_keys(input_client_encryption input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1238) · [mongoc-client-side-encryption.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2851)

  Source: [mongoc-client-side-encryption.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-274) · [LMX adapter: db.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4388) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4388)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cafcb61f2ebaa27b).

  <a id="reading-method-capi_cafcb61f2ebaa27b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L4344)

  **Call shape [`mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L4344):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_key_expiration(input_opts input_cache_expiration_ms)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-333)

  Source: [mongoc-client-side-encryption.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-159) · [LMX adapter: db.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4337)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_787a5835aaa05514).

  <a id="reading-method-capi_787a5835aaa05514"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L4332)

  **Call shape [`mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L4332):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_keyvault_client(input_opts input_keyvault_client)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-274)

  Source: [mongoc-client-side-encryption.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-139) · [LMX adapter: db.lm2:4325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4325) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:4325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4325)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7acce6531fff7fbf).

  <a id="reading-method-capi_7acce6531fff7fbf"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L4270)

  **Call shape [`mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L4270):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_keyvault_namespace(input_opts input_db input_coll)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-284)

  Source: [mongoc-client-side-encryption.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-143) · [LMX adapter: db.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4263)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7d04b603b5aac462).

  <a id="reading-method-capi_7d04b603b5aac462"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L4309)

  **Call shape [`mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L4309):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_kms_providers(input_opts input_kms_providers)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-300)

  Source: [mongoc-client-side-encryption.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-148) · [LMX adapter: db.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4302) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4302)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd61c36e9c6f2498).

  <a id="reading-method-capi_bd61c36e9c6f2498"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4475)

  **Call shape [`mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4475):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_remove_key_alt_name(input_client_encryption input_keyid input_keyaltname input_key_doc input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1266) · [mongoc-client-side-encryption.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2944)

  Source: [mongoc-client-side-encryption.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-284) · [LMX adapter: db.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4447) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4447)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec15f53774f13d28).

  <a id="reading-method-capi_ec15f53774f13d28"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L4420)

  **Call shape [`mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L4420):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey(input_client_encryption input_filter input_provider input_master_key input_result input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1190) · [mongoc-client-side-encryption.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2616)

  Source: [mongoc-client-side-encryption.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-186) · [LMX adapter: db.lm2:4401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4401) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4401)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_300cce4d397775ee).

  <a id="reading-method-capi_300cce4d397775ee"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L10882)

  **Call shape [`mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L10882):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_destroy(input_result)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1076)

  Source: [mongoc-client-side-encryption.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-165) · [LMX adapter: db.lm2:10877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10877)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6a439bf52cf5041).

  <a id="reading-method-capi_f6a439bf52cf5041"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L10873)

  **Call shape [`mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L10873):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result(input_result)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1088)

  Source: [mongoc-client-side-encryption.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-169) · [LMX adapter: db.lm2:10867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10867)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e0945f1caa7d4eab).

  <a id="reading-method-capi_e0945f1caa7d4eab"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L8304)

  **Call shape [`mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L8304):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1065)

  Source: [mongoc-client-side-encryption.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-162) · [LMX adapter: db.lm2:8299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8299)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_628eed20f3dd381a).

  <a id="reading-method-capi_628eed20f3dd381a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Automatic field encryption

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool`, `database`, `enc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `kms_provider` | A key ID/alternative names and KMS settings. A name array is accompanied by its element count; keyvault_client accesses the key vault. |
| `schema_map`, `encrypted_fields_map`, `tls_opts`, `extra`, `in_options`, `opt_out_options`, `bypass_auto_encryption`, `bypass_query_analysis` | Encrypted-field schemas, TLS settings and additional options. bypass flags control automatic encryption and query analysis. |

- [`db.document\mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10665)

  **Call shape [`mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10665):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-76)

  Source: [mongoc-client-side-encryption.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-67) · [LMX adapter: db.lm2:10661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10661)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_57902e4af9a09ae3).

  <a id="reading-method-capi_57902e4af9a09ae3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8164)

  **Call shape [`mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8164):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-70)

  Source: [mongoc-client-side-encryption.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-64) · [LMX adapter: db.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8159)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38ce1b9eb161e600).

  <a id="reading-method-capi_38ce1b9eb161e600"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L3029)

  **Call shape [`mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L3029):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_bypass_auto_encryption(input_opts input_bypass_auto_encryption)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-201)

  Source: [mongoc-client-side-encryption.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-98) · [LMX adapter: db.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3022)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_526830772e70aa55).

  <a id="reading-method-capi_526830772e70aa55"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L3039)

  **Call shape [`mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L3039):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_bypass_query_analysis(input_opts input_bypass_query_analysis)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-210)

  Source: [mongoc-client-side-encryption.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-102) · [LMX adapter: db.lm2:3033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3033)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b17dcb16b04725d7).

  <a id="reading-method-capi_b17dcb16b04725d7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L3051)

  **Call shape [`mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L3051):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_encrypted_fields_map(input_opts input_encrypted_fields_map)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-187)

  Source: [mongoc-client-side-encryption.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-94) · [LMX adapter: db.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3044) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3044)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6a1da96a01eee6d).

  <a id="reading-method-capi_d6a1da96a01eee6d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3062)

  **Call shape [`mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3062):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_extra(input_opts input_extra)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-219)

  Source: [mongoc-client-side-encryption.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-105) · [LMX adapter: db.lm2:3055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3055) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3055)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_122b96452fa82c11).

  <a id="reading-method-capi_122b96452fa82c11"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L3084)

  **Call shape [`mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L3084):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_schema_map(input_opts input_schema_map)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-173)

  Source: [mongoc-client-side-encryption.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-91) · [LMX adapter: db.lm2:3077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3077) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3077)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_28016dffcafafe9f).

  <a id="reading-method-capi_28016dffcafafe9f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L3095)

  **Call shape [`mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L3095):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_tls_opts(input_opts input_tls_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-163)

  Source: [mongoc-client-side-encryption.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-88) · [LMX adapter: db.lm2:3088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3088) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:3088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3088)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81af3e43f0e77ef4).

  <a id="reading-method-capi_81af3e43f0e77ef4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5310)

  **Call shape [`mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5310):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_enable_auto_encryption(input_client input_opts input_error)
  ```

  <a id="worked-capi_6b595e79514f96e3"></a>
  **LMX example · `mongoc_client_enable_auto_encryption`**

  Record the answer from `mongoc_client_enable_auto_encryption` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_client_enable_auto_encryption(client opts givenError)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-client.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2721)

  Source: [mongoc-client.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-268) · [LMX adapter: db.lm2:5299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5299) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5299)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6b595e79514f96e3).

  <a id="reading-method-capi_6b595e79514f96e3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L4582)

  **Call shape [`mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L4582):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_create_encrypted_collection(input_enc input_database input_name input_in_options input_opt_out_options input_kms_provider input_opt_masterkey input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1374) · [mongoc-client-side-encryption.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3263)

  Source: [mongoc-client-side-encryption.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-408) · [LMX adapter: db.lm2:4558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4558) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:4558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4558)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ef973e4ae26f1a6).

  <a id="reading-method-capi_0ef973e4ae26f1a6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L4702)

  **Call shape [`mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L4702):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_enable_auto_encryption(input_pool input_opts input_error)
  ```

  **C implementation:** [mongoc-client-pool.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-658)

  Source: [mongoc-client-pool.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-77) · [LMX adapter: db.lm2:4692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4692) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4692)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d667c6e60fad2773).

  <a id="reading-method-capi_d667c6e60fad2773"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Explicit encryption and decryption

| Arguments | Meaning and use |
| --- | --- |
| `client_encryption` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `value`, `ciphertext`, `expr`, `expr_out`, `algorithm`, `query_type`, `contention_factor` | Plaintext, ciphertext or a query expression. algorithm/query_type selects encryption behavior; expr_out receives the transformed expression. |
| `range_opts`, `str_min_query_length`, `str_max_query_length`, `case_sensitive`, `diacritic_sensitive`, `str_max_length`, `text_opts`, `string_opts` | Range/string-search settings: bounds, precision, sparsity and permitted lengths. Case and diacritic flags control string comparison. |

- [`db.document\mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L4494)

  **Call shape [`mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L4494):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_decrypt(input_client_encryption input_ciphertext input_value input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1350) · [mongoc-client-side-encryption.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3191)

  Source: [mongoc-client-side-encryption.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-311) · [LMX adapter: db.lm2:4480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4480) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4480)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8e4f5729326cd704).

  <a id="reading-method-capi_8e4f5729326cd704"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L4553)

  **Call shape [`mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L4553):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt(input_client_encryption input_value input_opts input_ciphertext input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1314) · [mongoc-client-side-encryption.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3081)

  Source: [mongoc-client-side-encryption.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-297) · [LMX adapter: db.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4536) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4536)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14a55b1d8a1b7552).

  <a id="reading-method-capi_14a55b1d8a1b7552"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L4442)

  **Call shape [`mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L4442):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_expression(input_client_encryption input_expr input_opts input_expr_out input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1332) · [mongoc-client-side-encryption.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3143)

  Source: [mongoc-client-side-encryption.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-304) · [LMX adapter: db.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4425) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4425)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_23ff1868c13bf948).

  <a id="reading-method-capi_23ff1868c13bf948"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10806)

  **Call shape [`mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10806):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-836)

  Source: [mongoc-client-side-encryption.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-320) · [LMX adapter: db.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10801)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e09c60fa00e05013).

  <a id="reading-method-capi_e09c60fa00e05013"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8244)

  **Call shape [`mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8244):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-513)

  Source: [mongoc-client-side-encryption.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-317) · [LMX adapter: db.lm2:8239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8239)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2114bb912794b0ef).

  <a id="reading-method-capi_2114bb912794b0ef"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L3974)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L3974):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_algorithm(input_opts input_algorithm)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-877)

  Source: [mongoc-client-side-encryption.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-331) · [LMX adapter: db.lm2:3967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3967)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fe4aa57bacc46a40).

  <a id="reading-method-capi_fe4aa57bacc46a40"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L4008)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L4008):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_contention_factor(input_opts input_contention_factor)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-889)

  Source: [mongoc-client-side-encryption.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-335) · [LMX adapter: db.lm2:4001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4001)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_424c08e09d1ba476).

  <a id="reading-method-capi_424c08e09d1ba476"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L3996)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L3996):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_query_type(input_opts input_query_type)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-900)

  Source: [mongoc-client-side-encryption.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-351) · [LMX adapter: db.lm2:3989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3989)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd92fbe6d1d6d107).

  <a id="reading-method-capi_bd92fbe6d1d6d107"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L4049)

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L4049):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_range_opts(input_opts input_range_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-998)

  Source: [mongoc-client-side-encryption.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-381) · [LMX adapter: db.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4041)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_270e15b32785a199).

  <a id="reading-method-capi_270e15b32785a199"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L4036)

  -------------------------------------------------------------------------- Explicit Encryption String Options --------------------------------------------------------------------------

  **Call shape [`mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L4036):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_string_opts(input_opts input_string_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1016)

  Source: [mongoc-client-side-encryption.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1011) · [mongoc-client-side-encryption.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-339) · [LMX adapter: db.lm2:4026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4026)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f87e0573f075002).

  <a id="reading-method-capi_9f87e0573f075002"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_text_opts`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45f9ca57cc1b7e00)

  **Call form `mongoc_client_encryption_encrypt_opts_set_text_opts`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-799)

  Source: [mongoc-client-side-encryption.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-497) · [LMX description: databases_mongo_c_driver.lmx:1800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1800)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45f9ca57cc1b7e00).

  <a id="reading-method-capi_45f9ca57cc1b7e00"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10816)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10816):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_destroy(input_range_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-820)

  Source: [mongoc-client-side-encryption.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-358) · [LMX adapter: db.lm2:10811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10811)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_12f83b732303edb6).

  <a id="reading-method-capi_12f83b732303edb6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8254)

  -------------------------------------------------------------------------- Explicit Encryption Range Options --------------------------------------------------------------------------

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8254):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-915)

  Source: [mongoc-client-side-encryption.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-910) · [mongoc-client-side-encryption.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-355) · [LMX adapter: db.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8247)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_35113da66c0f1d7f).

  <a id="reading-method-capi_35113da66c0f1d7f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L4097)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L4097):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_max(input_range_opts input_max)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-953)

  Source: [mongoc-client-side-encryption.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-373) · [LMX adapter: db.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4089) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4089)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a3868e0ae432f85).

  <a id="reading-method-capi_1a3868e0ae432f85"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L4109)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L4109):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_min(input_range_opts input_min)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-939)

  Source: [mongoc-client-side-encryption.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-369) · [LMX adapter: db.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4101) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: db.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4101)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_178e0bf8fd87c108).

  <a id="reading-method-capi_178e0bf8fd87c108"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L4061)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L4061):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_precision(input_range_opts input_precision)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-967)

  Source: [mongoc-client-side-encryption.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-377) · [LMX adapter: db.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4054)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e598db16bb396b53).

  <a id="reading-method-capi_e598db16bb396b53"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L4084)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L4084):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_sparsity(input_range_opts input_sparsity)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-930)

  Source: [mongoc-client-side-encryption.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-365) · [LMX adapter: db.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6223ea201b5f86cd).

  <a id="reading-method-capi_6223ea201b5f86cd"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L4072)

  **Call shape [`mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L4072):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_trim_factor(input_range_opts input_trim_factor)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-921)

  Source: [mongoc-client-side-encryption.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-361) · [LMX adapter: db.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4065)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0e867ae8490cfc3c).

  <a id="reading-method-capi_0e867ae8490cfc3c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10826)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10826):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_destroy(input_topts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-661)

  Source: [mongoc-client-side-encryption.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-271) · [LMX adapter: db.lm2:10821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10821)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_536ddb4cf2d69f57).

  <a id="reading-method-capi_536ddb4cf2d69f57"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8262)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8262):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-655)

  Source: [mongoc-client-side-encryption.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-268) · [LMX adapter: db.lm2:8257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8257)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_694d086335d3724d).

  <a id="reading-method-capi_694d086335d3724d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4121)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4121):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive(input_opts input_case_sensitive)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1039)

  Source: [mongoc-client-side-encryption.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-343) · [LMX adapter: db.lm2:4114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4114)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3dbd93fd477d45bd).

  <a id="reading-method-capi_3dbd93fd477d45bd"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4132)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4132):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive(input_opts input_diacritic_sensitive)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1048)

  Source: [mongoc-client-side-encryption.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-347) · [LMX adapter: db.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_96f6e35751b28078).

  <a id="reading-method-capi_96f6e35751b28078"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L4159)

  Setters for text opts

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L4159):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_prefix(input_opts input_popts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-622)

  Source: [mongoc-client-side-encryption.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-620) · [mongoc-client-side-encryption.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-253) · [LMX adapter: db.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4150)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e7536fed3737ae30).

  <a id="reading-method-capi_e7536fed3737ae30"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L4172)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L4172):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_substring(input_opts input_ssopts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-644)

  Source: [mongoc-client-side-encryption.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-263) · [LMX adapter: db.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4164)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_073f79e90119a034).

  <a id="reading-method-capi_073f79e90119a034"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L4145)

  **Call shape [`mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L4145):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_suffix(input_opts input_sopts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-633)

  Source: [mongoc-client-side-encryption.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-258) · [LMX adapter: db.lm2:4137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4137)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f277ce74cc300558).

  <a id="reading-method-capi_f277ce74cc300558"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10835)

  **Call shape [`mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10835):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_destroy(input_arg1)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-525)

  Source: [mongoc-client-side-encryption.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-215) · [LMX adapter: db.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10831) · [mongoc-client-side-encryption.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-525)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f4a9ec5a3e229d70).

  <a id="reading-method-capi_f4a9ec5a3e229d70"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8270)

  **Call shape [`mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8270):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-519)

  Source: [mongoc-client-side-encryption.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-206) · [LMX adapter: db.lm2:8265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8265)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6f5ab3bee2103c0).

  <a id="reading-method-capi_e6f5ab3bee2103c0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4185)

  **Call shape [`mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4185):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-531)

  Source: [mongoc-client-side-encryption.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-225) · [LMX adapter: db.lm2:4177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4177)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2877e6433ba87e24).

  <a id="reading-method-capi_2877e6433ba87e24"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4197)

  **Call shape [`mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4197):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-540)

  Source: [mongoc-client-side-encryption.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-229) · [LMX adapter: db.lm2:4189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4189)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a578306c9d87546e).

  <a id="reading-method-capi_a578306c9d87546e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10844)

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10844):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_destroy(input_arg1)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-587)

  Source: [mongoc-client-side-encryption.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-221) · [LMX adapter: db.lm2:10840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10840) · [mongoc-client-side-encryption.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-587)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a5e26f763fe93182).

  <a id="reading-method-capi_a5e26f763fe93182"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8279)

  Substring opts

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8279):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-581)

  Source: [mongoc-client-side-encryption.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-579) · [mongoc-client-side-encryption.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-212) · [LMX adapter: db.lm2:8273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8273)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_78baec25eaf81e06).

  <a id="reading-method-capi_78baec25eaf81e06"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L4209)

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L4209):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length(input_opts input_str_max_length)
  ```

  <a id="worked-capi_7bdbb52acfa6f9ea"></a>
  **LMX example · `mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`**

  Call `mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length` only after a settings change.

  ```lm2
  if: settingsChanged
      db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length(opts str_max_length)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [mongoc-client-side-encryption.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-594)

  Source: [mongoc-client-side-encryption.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-241) · [LMX adapter: db.lm2:4202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4202)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7bdbb52acfa6f9ea).

  <a id="reading-method-capi_7bdbb52acfa6f9ea"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4221)

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4221):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-603)

  Source: [mongoc-client-side-encryption.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-245) · [LMX adapter: db.lm2:4213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4213)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_31ac4dc325d06158).

  <a id="reading-method-capi_31ac4dc325d06158"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4233)

  **Call shape [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4233):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-612)

  Source: [mongoc-client-side-encryption.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-249) · [LMX adapter: db.lm2:4225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4225)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42578e086de3c277).

  <a id="reading-method-capi_42578e086de3c277"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10853)

  **Call shape [`mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10853):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_destroy(input_arg1)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-556)

  Source: [mongoc-client-side-encryption.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-218) · [LMX adapter: db.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10849) · [mongoc-client-side-encryption.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-556)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aea404f04c36a769).

  <a id="reading-method-capi_aea404f04c36a769"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8288)

  Suffix opts

  **Call shape [`mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8288):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-550)

  Source: [mongoc-client-side-encryption.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-548) · [mongoc-client-side-encryption.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-209) · [LMX adapter: db.lm2:8282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8282)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1c58a9ea9913773).

  <a id="reading-method-capi_e1c58a9ea9913773"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4246)

  **Call shape [`mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4246):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-562)

  Source: [mongoc-client-side-encryption.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-233) · [LMX adapter: db.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4238)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14b492fc86bc67b1).

  <a id="reading-method-capi_14b492fc86bc67b1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4258)

  **Call shape [`mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4258):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-571)

  Source: [mongoc-client-side-encryption.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-237) · [LMX adapter: db.lm2:4250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4250)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ebe543cce5242b13).

  <a id="reading-method-capi_ebe543cce5242b13"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_251e5bf103bd9b61)

  **Call form `mongoc_client_encryption_encrypt_text_opts_destroy`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-793)

  Source: [mongoc-client-side-encryption.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-493) · [LMX description: databases_mongo_c_driver.lmx:1828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1828)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_251e5bf103bd9b61).

  <a id="reading-method-capi_251e5bf103bd9b61"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e4ea0c384a925ef)

  **Call form `mongoc_client_encryption_encrypt_text_opts_new`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-787)

  Source: [mongoc-client-side-encryption.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-489) · [LMX description: databases_mongo_c_driver.lmx:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e4ea0c384a925ef).

  <a id="reading-method-capi_5e4ea0c384a925ef"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_79760b47de1ba220)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-806)

  Source: [mongoc-client-side-encryption.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-502) · [LMX description: databases_mongo_c_driver.lmx:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1830)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_79760b47de1ba220).

  <a id="reading-method-capi_79760b47de1ba220"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eae5c74e339f711e)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-813)

  Source: [mongoc-client-side-encryption.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-506) · [LMX description: databases_mongo_c_driver.lmx:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1831)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eae5c74e339f711e).

  <a id="reading-method-capi_eae5c74e339f711e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_prefix`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150595cfb49429f9)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_prefix`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-763)

  Source: [mongoc-client-side-encryption.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-474) · [LMX description: databases_mongo_c_driver.lmx:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1832)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150595cfb49429f9).

  <a id="reading-method-capi_150595cfb49429f9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_substring`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cbd8f0858b600a66)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_substring`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-779)

  Source: [mongoc-client-side-encryption.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-484) · [LMX description: databases_mongo_c_driver.lmx:1833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1833)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cbd8f0858b600a66).

  <a id="reading-method-capi_cbd8f0858b600a66"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_suffix`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d127e8697c2502f6)

  **Call form `mongoc_client_encryption_encrypt_text_opts_set_suffix`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-771)

  Source: [mongoc-client-side-encryption.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-479) · [LMX description: databases_mongo_c_driver.lmx:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1834)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d127e8697c2502f6).

  <a id="reading-method-capi_d127e8697c2502f6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_prefix_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3bf729e5c15e0c97)

  **Call form `mongoc_client_encryption_encrypt_text_prefix_opts_destroy`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-695)

  Source: [mongoc-client-side-encryption.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-435) · [LMX description: databases_mongo_c_driver.lmx:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1835) · [mongoc-client-side-encryption.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-695)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3bf729e5c15e0c97).

  <a id="reading-method-capi_3bf729e5c15e0c97"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_prefix_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_508eb32a2855d172)

  -------------------------------------------------------------------------- Deprecated "text" API wrappers. These forward to the "string" equivalents. --------------------------------------------------------------------------

  **Call form `mongoc_client_encryption_encrypt_text_prefix_opts_new`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-677)

  Source: [mongoc-client-side-encryption.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-672) · [mongoc-client-side-encryption.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-423) · [LMX description: databases_mongo_c_driver.lmx:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1836)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_508eb32a2855d172).

  <a id="reading-method-capi_508eb32a2855d172"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0f4b67954e586ddc)

  **Call form `mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-714)

  Source: [mongoc-client-side-encryption.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-446) · [LMX description: databases_mongo_c_driver.lmx:1837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1837)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0f4b67954e586ddc).

  <a id="reading-method-capi_0f4b67954e586ddc"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1d9d0a9e8e69f56e)

  **Call form `mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-721)

  Source: [mongoc-client-side-encryption.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-450) · [LMX description: databases_mongo_c_driver.lmx:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1838)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1d9d0a9e8e69f56e).

  <a id="reading-method-capi_1d9d0a9e8e69f56e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cde65274a181458c)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_destroy`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-707)

  Source: [mongoc-client-side-encryption.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-442) · [LMX description: databases_mongo_c_driver.lmx:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1839) · [mongoc-client-side-encryption.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-707)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cde65274a181458c).

  <a id="reading-method-capi_cde65274a181458c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed7cae4f41e5a59)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_new`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-689)

  Source: [mongoc-client-side-encryption.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-431) · [LMX description: databases_mongo_c_driver.lmx:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1840)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed7cae4f41e5a59).

  <a id="reading-method-capi_0ed7cae4f41e5a59"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bcc5bc4ded5a6580)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-742)

  Source: [mongoc-client-side-encryption.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-462) · [LMX description: databases_mongo_c_driver.lmx:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bcc5bc4ded5a6580).

  <a id="reading-method-capi_bcc5bc4ded5a6580"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6a84daecb1c7856)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-749)

  Source: [mongoc-client-side-encryption.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-466) · [LMX description: databases_mongo_c_driver.lmx:1842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1842)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6a84daecb1c7856).

  <a id="reading-method-capi_e6a84daecb1c7856"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c92c65cf382c9a15)

  **Call form `mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-756)

  Source: [mongoc-client-side-encryption.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-470) · [LMX description: databases_mongo_c_driver.lmx:1843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1843)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c92c65cf382c9a15).

  <a id="reading-method-capi_c92c65cf382c9a15"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_suffix_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7a7fcb2b0fa79edb)

  **Call form `mongoc_client_encryption_encrypt_text_suffix_opts_destroy`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-701)

  Source: [mongoc-client-side-encryption.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-439) · [LMX description: databases_mongo_c_driver.lmx:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1844) · [mongoc-client-side-encryption.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-701)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7a7fcb2b0fa79edb).

  <a id="reading-method-capi_7a7fcb2b0fa79edb"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_suffix_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_36e2bbbaee0a5e90)

  **Call form `mongoc_client_encryption_encrypt_text_suffix_opts_new`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-683)

  Source: [mongoc-client-side-encryption.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-427) · [LMX description: databases_mongo_c_driver.lmx:1845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1845)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_36e2bbbaee0a5e90).

  <a id="reading-method-capi_36e2bbbaee0a5e90"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45838d6580c18da0)

  **Call form `mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-728)

  Source: [mongoc-client-side-encryption.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-454) · [LMX description: databases_mongo_c_driver.lmx:1846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1846)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45838d6580c18da0).

  <a id="reading-method-capi_45838d6580c18da0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_669d38d6b9978504)

  **Call form `mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client-side-encryption.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-735)

  Source: [mongoc-client-side-encryption.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-458) · [LMX description: databases_mongo_c_driver.lmx:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1847)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_669d38d6b9978504).

  <a id="reading-method-capi_669d38d6b9978504"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Encryption context and options

| Arguments | Meaning and use |
| --- | --- |
| `client`, `client_encryption`, `enc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `tls_opts` | Encrypted-field schemas, TLS settings and additional options. bypass flags control automatic encryption and query analysis. |

- [`db.document\mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L10891)

  **Call shape [`mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L10891):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_destroy(input_client_encryption)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1308) · [mongoc-client-side-encryption.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2511)

  Source: [mongoc-client-side-encryption.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-176) · [LMX adapter: db.lm2:10887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10887)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b083bd735cac30f7).

  <a id="reading-method-capi_b083bd735cac30f7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L10901)

  **Call shape [`mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L10901):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_get_crypt_shared_version(input_enc)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:3472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3472)

  Source: [mongoc-client-side-encryption.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-405) · [LMX adapter: db.lm2:10896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10896)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42695f2b3c0c8887).

  <a id="reading-method-capi_42695f2b3c0c8887"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L4297)

  **Call shape [`mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L4297):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_new(input_opts input_error)
  ```

  **C implementation — source variants:** [mongoc-client-side-encryption.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-1298) · [mongoc-client-side-encryption.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-2445)

  Source: [mongoc-client-side-encryption.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-173) · [LMX adapter: db.lm2:4289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4289) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:4289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4289)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a50ed8b5430bd28d).

  <a id="reading-method-capi_a50ed8b5430bd28d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10862)

  **Call shape [`mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10862):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-260)

  Source: [mongoc-client-side-encryption.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-136) · [LMX adapter: db.lm2:10858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10858)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_317e33ac9fd02346).

  <a id="reading-method-capi_317e33ac9fd02346"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8296)

  **Call shape [`mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8296):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_new()
  ```

  **C implementation:** [mongoc-client-side-encryption.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-254)

  Source: [mongoc-client-side-encryption.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-133) · [LMX adapter: db.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8291)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c96899defe2a279b).

  <a id="reading-method-capi_c96899defe2a279b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L4320)

  **Call shape [`mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L4320):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_tls_opts(input_opts input_tls_opts)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-313)

  Source: [mongoc-client-side-encryption.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-151) · [LMX adapter: db.lm2:4313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4313) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:4313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4313)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1bea4571014f9c9d).

  <a id="reading-method-capi_1bea4571014f9c9d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L9555)

  **Call shape [`mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L9555):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_crypt_shared_version(input_client)
  ```

  <a id="worked-capi_8d6a1c5e53fa01c8"></a>
  **LMX example · `mongoc_client_get_crypt_shared_version`**

  Save the address returned by `mongoc_client_get_crypt_shared_version` and check it before accessing the data.

  ```lm2
  const: address :@char db.document\mongo_c_driver\mongoc_client_get_crypt_shared_version(client)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [mongoc-client-side-encryption.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-3483)

  Source: [mongoc-client.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-271) · [LMX adapter: db.lm2:9549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9549) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:9549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9549)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8d6a1c5e53fa01c8).

  <a id="reading-method-capi_8d6a1c5e53fa01c8"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
