# Document databases

Document databases — the libbson, MongoDB C Driver and utf8proc libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver and utf8proc | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L932) | BSON document construction plus MongoDB client APIs. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Clients, servers and connection options](db-document--connection.en.md) | 89 |
| [Collections, queries and indexes](db-document--collections.en.md) | 73 |
| [Bulk updates](db-document--bulk.en.md) | 114 |
| [Sessions, transactions and guarantees](db-document--transactions.en.md) | 99 |
| [Encryption and key management](db-document--encryption.en.md) | 103 |
| [Monitoring and diagnostics](db-document--monitoring.en.md) | 136 |
| [Protocol and network streams](db-document--protocol.en.md) | 115 |

## Contents

- [Credentials and access tokens](#purpose-authentication)
- [Databases](#purpose-databases)
- [Documents and values](#purpose-values)
- [Cursors and change streams](#purpose-cursor)
- [Streaming file storage](#purpose-files)
- [Unicode and text normalization](#purpose-unicode)
- [Initialization and resources](#purpose-runtime)

<a id="purpose-authentication"></a>
## Credentials and access tokens

An authentication callback receives request parameters and supplies credentials. OIDC, GCP and Azure have separate token objects, expiration information and cleanup operations.

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `out` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `params`, `req`, `cred`, `opts`, `token`, `access_token`, `token_resource`, `metadata_path` | Credential-request settings, a token and its lifetime. Audience/resource identifies the service for which the token is requested. |
| `callback`, `fn`, `opt_port`, `opt_extra_headers`, `userdata`, `user_data`, `opt_host`, `opt_imds_host` | A credential-acquisition callback, its user data and token-service request settings. |

- [`db\document\gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L11817)

  Destroy and zero-fill GCP service account token

  **Call shape [`gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L11817):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_destroy(input_token)
  ```

  **C implementation:** [service-gcp.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=en#line-107)

  Source: [service-gcp.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-83) · [LMX adapter: db.lm2:11812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11812) · [service-gcp.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-89) · [LMX adapter: db.lm2:11812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11812)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6878b3a0c579308).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2335)

  Attempt to obtain a new GCP service account token from a GCP metadata server.

  **Result:** true Upon success
  false Otherwise. Sets an error via `error`

  **Call shape [`gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2335):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_from_gcp_server(input_out input_opt_host input_opt_port input_opt_extra_headers input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre: `*out` must be in a non-owning state (e.g. uninitialized or zero-initialized).

  </details>

  **C implementation:** [service-gcp.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=en#line-162)

  Source: [service-gcp.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-108) · [LMX adapter: db.lm2:2320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2320) · [service-gcp.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-126) · [LMX adapter: db.lm2:2320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2320)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9c0d881ae2ab1bd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2353)

  Try to parse a GCP access token from the metadata server JSON response

  **Result:** true If 'out' was successfully initialized to a token.
  false Otherwise

  **Call shape [`gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2353):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_try_parse_from_json(input_out input_json input_len input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre: `*out` must be in a non-owning state (e.g. uninitialized or zero-initialized).
  note: The 'out' token must later be given to gcp_access_token_destroy

  </details>

  **C implementation:** [service-gcp.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=en#line-116)

  Source: [service-gcp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-92) · [LMX adapter: db.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2340) · [service-gcp.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-106) · [LMX adapter: db.lm2:2340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2340)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_562d8007c6b25662).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L11807)

  Destroy an GCP request created with gcp_request_init()

  **Call shape [`gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L11807):**

  ```lm2
  db\document\mongo_c_driver\gcp_request_destroy(input_req)
  ```

  **C implementation:** [service-gcp.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=en#line-92)

  Source: [service-gcp.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-75) · [LMX adapter: db.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11801) · [service-gcp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-81) · [LMX adapter: db.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11801)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a163e8c5103240e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2315)

  Initialize a new GCP HTTP request

  **Result:** true Upon success
  false Otherwise. Sets an error via `error`

  **Call shape [`gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2315):**

  ```lm2
  db\document\mongo_c_driver\gcp_request_init(input_req input_metadata_path input_opt_audience input_opt_host input_opt_port input_opt_extra_headers)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: the request must later be destroyed with gcp_request_destroy

  </details>

  **C implementation:** [service-gcp.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=en#line-31)

  Source: [service-gcp.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-50) · [LMX adapter: db.lm2:2297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2297) · [service-gcp.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=en#line-67) · [LMX adapter: db.lm2:2297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2297)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_342e06d4c6a0c10c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L11849)

  Destroy and zero-fill an access token object

  **Call shape [`mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L11849):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_destroy(input_token)
  ```

  **C implementation:** [mcd-azure.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=en#line-179)

  Source: [mcd-azure.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-66) · [LMX adapter: db.lm2:11844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11844) · [mcd-azure.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-72) · [LMX adapter: db.lm2:11844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11844)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c6a0b364b1580501).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L1540)

  Attempt to obtain a new OAuth2 access token from an Azure IMDS HTTP server.

  **Result:** true Upon success
  false Otherwise. Sets an error via `error`

  **Call shape [`mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L1540):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_from_imds(input_out input_token_resource input_opt_imds_host input_opt_port input_opt_extra_headers input_opt_timer input_opt_client_id input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre: `*out` must be in a non-owning state (e.g. uninitialized or zero-initialized).

  </details>

  **C implementation:** [mcd-azure.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=en#line-191)

  Source: [mcd-azure.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-122) · [LMX adapter: db.lm2:1519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1519) · [mcd-azure.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-140) · [LMX adapter: db.lm2:1519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1519)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d72878e02fdc0003).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L2389)

  Try to parse an Azure access token from an IMDS metadata JSON response

  **Result:** true If 'out' was successfully initialized to a token.
  false Otherwise

  **Call shape [`mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L2389):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_try_init_from_json_str(input_out input_json input_len input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre: `*out` must be in a non-owning state (e.g. uninitialized or zero-initialized).
  note: The 'out' token must later be given to @ref
  mcd_azure_access_token_destroy

  </details>

  **C implementation:** [mcd-azure.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=en#line-102)

  Source: [mcd-azure.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-46) · [LMX adapter: db.lm2:2376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2376) · [mcd-azure.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-61) · [LMX adapter: db.lm2:2376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2376)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cab7d8908fef94df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L11860)

  Destroy an IMDS request created with mcd_azure_imds_request_init()

  **Call shape [`mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L11860):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_imds_request_destroy(input_req)
  ```

  **C implementation:** [mcd-azure.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=en#line-92)

  Source: [mcd-azure.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-114) · [LMX adapter: db.lm2:11854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11854) · [mcd-azure.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-120) · [LMX adapter: db.lm2:11854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11854)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_03b9da6c1ab47a33).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L2412)

  Initialize a new IMDS HTTP request

  **Result:** true Upon success.
  false Otherwise.

  **Call shape [`mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L2412):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_imds_request_init(input_req input_token_resource input_opt_imds_host input_opt_port input_opt_extra_headers input_opt_client_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: the request must later be destroyed with mcd_azure_imds_request_destroy, even on error.

  </details>

  **C implementation:** [mcd-azure.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=en#line-32)

  Source: [mcd-azure.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-91) · [LMX adapter: db.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2394) · [mcd-azure.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=en#line-107) · [LMX adapter: db.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2394)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b3899b83a4ceb8f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L3104)

  **Call shape [`mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L3104):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_kms_credential_provider_callback(input_opts input_fn input_userdata)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-232)

  Source: [mongoc-client-side-encryption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-108) · [LMX adapter: db.lm2:3095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3095)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ee225e7e687d999).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:108 (mongo_c_driver: mongoc_auto_encryption_opts_set_kms_credential_provider_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-108) · [LMX adapter: db.lm2:3095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3095)

- [`db\document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L4380)

  **Call shape [`mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L4380):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_kms_credential_provider_callback(input_opts input_fn input_userdata)
  ```

  **C implementation:** [mongoc-client-side-encryption.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=en#line-323)

  Source: [mongoc-client-side-encryption.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-154) · [LMX adapter: db.lm2:4371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4371)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_56f15609536fc29e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mongoc-client-side-encryption.h:154 (mongo_c_driver: mongoc_client_encryption_opts_set_kms_credential_provider_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=en#line-154) · [LMX adapter: db.lm2:4371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4371)

- [`db\document\mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L4731)

  **Call shape [`mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L4731):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_oidc_callback(input_pool input_callback)
  ```

  **C implementation:** [mongoc-client-pool.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-695)

  Source: [mongoc-client-pool.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-88) · [LMX adapter: db.lm2:4723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4723)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0a755d94546b3eb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5277)

  **Call shape [`mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5277):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_oidc_callback(input_client input_callback)
  ```

  **C implementation:** [mongoc-client.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2800)

  Source: [mongoc-client.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-281) · [LMX adapter: db.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5268) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5268)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ea67f03b8a6142a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L12490)

  **Call shape [`mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L12490):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_destroy(input_callback)
  ```

  **C implementation:** [mongoc-oidc-callback.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-68)

  Source: [mongoc-oidc-callback.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-43) · [LMX adapter: db.lm2:12485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12485)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a356454075850683).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L11064)

  **Call shape [`mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L11064):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_get_fn(input_callback)
  ```

  **C implementation:** [mongoc-oidc-callback.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-76)

  Source: [mongoc-oidc-callback.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-46) · [LMX adapter: db.lm2:11058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11058)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_995c1d334d8efa76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11074)

  **Call shape [`mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11074):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_get_user_data(input_callback)
  ```

  **C implementation:** [mongoc-oidc-callback.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-83)

  Source: [mongoc-oidc-callback.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-49) · [LMX adapter: db.lm2:11068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11068)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b33d529c9fcf0ece).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L8901)

  **Call shape [`mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L8901):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_new(input_fn)
  ```

  **C implementation:** [mongoc-oidc-callback.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-44)

  Source: [mongoc-oidc-callback.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-37) · [LMX adapter: db.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8896)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_52ce8d64f2801344).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L1578)

  **Call shape [`mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L1578):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_new_with_user_data(input_fn input_user_data)
  ```

  **C implementation:** [mongoc-oidc-callback.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-56)

  Source: [mongoc-oidc-callback.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-40) · [LMX adapter: db.lm2:1571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1571)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be0ea1d344df17e2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L12480)

  **Call shape [`mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L12480):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_cancel_with_timeout(input_params)
  ```

  **C implementation:** [mongoc-oidc-callback.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-181)

  Source: [mongoc-oidc-callback.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-67) · [LMX adapter: db.lm2:12474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12474)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3b387a39ce2d63c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L11033)

  **Call shape [`mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L11033):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_timeout(input_params)
  ```

  **C implementation:** [mongoc-oidc-callback.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-144)

  Source: [mongoc-oidc-callback.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-61) · [LMX adapter: db.lm2:11027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11027)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c7ed0bef887e47b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11053)

  **Call shape [`mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11053):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_user_data(input_params)
  ```

  **C implementation:** [mongoc-oidc-callback.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-130)

  Source: [mongoc-oidc-callback.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-58) · [LMX adapter: db.lm2:11047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11047)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ce44baf9e59a48f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L11023)

  **Call shape [`mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L11023):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_username(input_params)
  ```

  **C implementation:** [mongoc-oidc-callback.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-166)

  Source: [mongoc-oidc-callback.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-64) · [LMX adapter: db.lm2:11017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11017)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9676240889dd5962).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L11043)

  **Call shape [`mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L11043):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_version(input_params)
  ```

  <a id="worked-capi_7f4e2ae11c2700bf"></a>
  **LMX example · `mongoc_oidc_callback_params_get_version`**

  Compare the version number with a previously recorded `expectedVersion`.

  ```lm2
  int32_t: versionCode := db\document\mongo_c_driver\mongoc_oidc_callback_params_get_version(params)
  int: sameVersion := versionCode = expectedVersion
  ```

  If they differ, both numbers remain available for display.

  **C implementation:** [mongoc-oidc-callback.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-116)

  Source: [mongoc-oidc-callback.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-55) · [LMX adapter: db.lm2:11037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11037)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7f4e2ae11c2700bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L7092)

  **Call shape [`mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L7092):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_set_user_data(input_callback input_user_data)
  ```

  **C implementation:** [mongoc-oidc-callback.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-90)

  Source: [mongoc-oidc-callback.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-52) · [LMX adapter: db.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_161ad105451cfbb1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L12500)

  **Call shape [`mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L12500):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_destroy(input_cred)
  ```

  **C implementation:** [mongoc-oidc-callback.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-238)

  Source: [mongoc-oidc-callback.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-76) · [LMX adapter: db.lm2:12495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12495)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_818ec5aba9ad874a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L11085)

  **Call shape [`mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L11085):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_get_access_token(input_cred)
  ```

  **C implementation:** [mongoc-oidc-callback.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-247)

  Source: [mongoc-oidc-callback.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-79) · [LMX adapter: db.lm2:11079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11079)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c24e56a89676c9b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L11095)

  **Call shape [`mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L11095):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_get_expires_in(input_cred)
  ```

  **C implementation:** [mongoc-oidc-callback.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-254)

  Source: [mongoc-oidc-callback.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-82) · [LMX adapter: db.lm2:11089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11089)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d9c646b9999cdc18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L1162)

  **Call shape [`mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L1162):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_new(input_access_token)
  ```

  **C implementation:** [mongoc-oidc-callback.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-203)

  Source: [mongoc-oidc-callback.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-70) · [LMX adapter: db.lm2:1157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1157)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6234ebf70003043).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L1399)

  **Call shape [`mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L1399):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_new_with_expires_in(input_access_token input_expires_in)
  ```

  **C implementation:** [mongoc-oidc-callback.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=en#line-218)

  Source: [mongoc-oidc-callback.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=en#line-73) · [LMX adapter: db.lm2:1392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1392)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6a79dcee09dbea18).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L11576)

  **Call shape [`mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L11576):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_credentials(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2148)

  Source: [mongoc-uri.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-189) · [LMX adapter: db.lm2:11564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11564) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b3133f8480074e3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-databases"></a>
## Databases

Obtain a database object from a client by name. Use it for commands, collection discovery and metadata; destroying the client-side object is separate from dropping the server-side database.

| Arguments | Meaning and use |
| --- | --- |
| `database`, `client`, `db` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `uri`, `username`, `name`, `password` | A database/collection name or connection address and settings. URI methods read or change an option; fallback is used when that value is absent. |
| `command`, `pipeline` | A BSON command, pipeline, selection condition or new data. For multiple documents, n_documents specifies the array length. |
| `opts`, `read_prefs` | Execution options and read/write-acknowledgment settings. Supply the operation’s options document or prepared read/write-concern object. |

- [`db\document\mongoc_client_find_databases`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e31ef7b9bb0807ff)

  **Call form `mongoc_client_find_databases`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2318)

  Source: [mongoc-client.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-205) · [LMX description: databases_mongo_c_driver.lmx:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1866) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX description: databases_mongo_c_driver.lmx:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1866)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e31ef7b9bb0807ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5229)

  **Call shape [`mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5229):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_find_databases_with_opts(input_client input_opts)
  ```

  **C implementation:** [mongoc-client.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2329)

  Source: [mongoc-client.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-209) · [LMX adapter: db.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5220) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5220)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9d2f72bfe741a166).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L4949)

  --------------------------------------------------------------------------

  **Result:** A newly allocated mongoc_database_t.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Upstream usage excerpt:**

  ```c

  mongoc_client_set_error_api(client, 2);

  bson_init(&ping);
  bson_append_int32(&ping, "ping", 4, 1);
  database = mongoc_client_get_database(client, "test");
  r = mongoc_database_command_with_opts(database, &ping, NULL, NULL, &reply, &error);

  if (r) {
     str = bson_as_canonical_extended_json(&reply, NULL);
     fprintf(stdout, "%s\n", str);
     bson_free(str);
  } else {
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L4949):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_database(input_client input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_database --

  Fetches a newly allocated database structure to communicate with
  a database over @client.

  should be a db name such as "test".

  This structure should be freed when the caller is done with it
  using mongoc_database_destroy().

  </details>

  **C implementation:** [mongoc-client.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1359)

  Source: [mongoc-client.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1336) · [mongoc-client.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-183) · [LMX adapter: db.lm2:4938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4938)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_62a64e8fced6fc86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database_names`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc35e4c18bdadda5)

  **Call form `mongoc_client_get_database_names`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-client.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2273)

  Source: [mongoc-client.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-197) · [LMX description: databases_mongo_c_driver.lmx:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1871) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX description: databases_mongo_c_driver.lmx:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1871)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc35e4c18bdadda5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5246)

  **Call shape [`mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5246):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_database_names_with_opts(input_client input_opts input_error)
  ```

  **C implementation:** [mongoc-client.c:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2280)

  Source: [mongoc-client.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-201) · [LMX adapter: db.lm2:5234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5234) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5234)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_191e2615c036862c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L12197)

  --------------------------------------------------------------------------

  **Result:** A newly allocated mongoc_database_t or NULL.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L12197):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_default_database(input_client)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_default_database --

  Get the database named in the MongoDB connection URI, or NULL
  if none was specified in the URI.

  This structure should be freed when the caller is done with it
  using mongoc_database_destroy().

  </details>

  **C implementation:** [mongoc-client.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1389)

  Source: [mongoc-client.c:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1368) · [mongoc-client.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-186) · [LMX adapter: db.lm2:12188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12188)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5de5a4a5d003c75f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L6271)

  mongoc_database_add_user:

  **Result:** None.
  Side effects: None.

  **Call shape [`mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L6271):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_add_user(input_database input_username input_password input_roles input_custom_data input_error)
  ```

  **C implementation:** [mongoc-database.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-409)

  Source: [mongoc-database.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-394) · [mongoc-database.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-49) · [LMX adapter: db.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6253)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b890b27a047bc83e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6538)

  **Call shape [`mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6538):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_command_simple(input_database input_command input_read_prefs input_reply input_error)
  ```

  **C implementation:** [mongoc-database.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-181)

  Source: [mongoc-database.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-97) · [LMX adapter: db.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6520) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6520)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_af6c2b9fdefc5832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6464)

  **Upstream usage excerpt:**

  ```c
  mongoc_client_set_error_api(client, 2);

  bson_init(&ping);
  bson_append_int32(&ping, "ping", 4, 1);
  database = mongoc_client_get_database(client, "test");
  r = mongoc_database_command_with_opts(database, &ping, NULL, NULL, &reply, &error);

  if (r) {
     str = bson_as_canonical_extended_json(&reply, NULL);
     fprintf(stdout, "%s\n", str);
     bson_free(str);
  } else {
     fprintf(stderr, "Ping failure: %s\n", error.message);
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6464):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-database.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-278)

  Source: [mongoc-database.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-89) · [LMX adapter: db.lm2:6443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6443) · [mongoc-ping.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fmongoc-ping.c&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2e8917531b6840d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L12292)

  --------------------------------------------------------------------------

  **Result:** A copy of this database.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L12292):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_copy(input_database)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_database_copy --

  Returns a copy of @database that needs to be freed by calling
  mongoc_database_destroy.

  </details>

  **C implementation:** [mongoc-database.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-170)

  Source: [mongoc-database.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-152) · [mongoc-database.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-66) · [LMX adapter: db.lm2:12283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12283)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_193af88b3674d7e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L12314)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  Everything.

  --------------------------------------------------------------------------

  **Upstream usage excerpt:**

  ```c
        fprintf(stderr, "Ping failure: %s\n", error.message);
     }

     bson_destroy(&ping);
     bson_destroy(&reply);
     mongoc_database_destroy(database);
     mongoc_uri_destroy(uri);
     mongoc_client_destroy(client);

     return r ? 0 : 3;
  }
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L12314):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_destroy(input_database)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_database_destroy --

  Releases resources associated with @database.

  </details>

  **C implementation:** [mongoc-database.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-103)

  Source: [mongoc-database.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-86) · [mongoc-database.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-57) · [LMX adapter: db.lm2:12306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12306)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2a3491a3c9cfa3ee).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L6340)

  --------------------------------------------------------------------------

  **Result:** true if @database was dropped.

  Side effects:

  **Call shape [`mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L6340):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_drop(input_database input_error)
  ```

  <a id="worked-capi_f0dd057c68bc239f"></a>
  **LMX example · `mongoc_database_drop`**

  Record the answer from `mongoc_database_drop` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_database_drop(database givenError)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_database_drop --

  Requests that the MongoDB server drops @database, including all
  collections and indexes associated with @database.

  Make sure this is really what you want!

  may be set.

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [mongoc-database.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-320)

  Source: [mongoc-database.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-300) · [mongoc-database.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-104) · [LMX adapter: db.lm2:6329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6329)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f0dd057c68bc239f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6379)

  **Call shape [`mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6379):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_drop_with_opts(input_database input_opts input_error)
  ```

  **C implementation:** [mongoc-database.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-327)

  Source: [mongoc-database.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-107) · [LMX adapter: db.lm2:6367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6367) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6367)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b0b0d4851d08390e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L12302)

  **Call shape [`mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L12302):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_name(input_database)
  ```

  **C implementation:** [mongoc-database.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-1229)

  Source: [mongoc-database.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-40) · [LMX adapter: db.lm2:12296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12296) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:12296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_06d5ded3817bb2a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6480)

  **Call shape [`mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6480):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_read_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-database.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-213)

  Source: [mongoc-database.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-69) · [LMX adapter: db.lm2:6443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6443) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6443)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8cb4afc48659b70d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6495)

  **Call shape [`mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6495):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_read_write_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-database.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-255)

  Source: [mongoc-database.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-81) · [LMX adapter: db.lm2:6443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6443) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6443)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d7c7368204cd5863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L6348)

  **Call shape [`mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L6348):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_remove_all_users(input_database input_error)
  ```

  **C implementation:** [mongoc-database.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-376)

  Source: [mongoc-database.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-46) · [LMX adapter: db.lm2:6329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6329) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6329)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_261b6948e8df8afe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L6305)

  **Call shape [`mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L6305):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_remove_user(input_database input_username input_error)
  ```

  **C implementation:** [mongoc-database.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-356)

  Source: [mongoc-database.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-43) · [LMX adapter: db.lm2:6294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6294) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6294)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b3850f2da0a99c92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L1939)

  **Call shape [`mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L1939):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_watch(input_db input_pipeline input_opts)
  ```

  **C implementation:** [mongoc-database.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-1238)

  Source: [mongoc-database.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-148) · [LMX adapter: db.lm2:1927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1927) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:1927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1927)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_33c9d0179f79e9c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6418)

  **Call shape [`mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6418):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_write_command_with_opts(input_database input_command input_opts input_reply input_error)
  ```

  **C implementation:** [mongoc-database.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=en#line-236)

  Source: [mongoc-database.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=en#line-77) · [LMX adapter: db.lm2:6400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6400) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6400)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2f5afc8e46e6e86a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L11508)

  **Call shape [`mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L11508):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_database(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2506)

  Source: [mongoc-uri.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-120) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9ba9ca2ede083cba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L7698)

  **Call shape [`mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L7698):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_database(input_uri input_database)
  ```

  **C implementation:** [mongoc-uri.c:2513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2513)

  Source: [mongoc-uri.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-123) · [LMX adapter: db.lm2:7690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7690) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b8292586ea5fbb18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-values"></a>
## Documents and values

BCON builds BSON from a sequence of field descriptions. Nested documents and arrays have their own boundaries, while helper checks identify the types of supplied values.

| Arguments | Meaning and use |
| --- | --- |
| `_t`, `bson`, `ctx`, `varargs`, `opt`, `val`, `va`, `ap` | BCON takes a document, construction context and a sequence of markers and values. Each marker determines how to read the next argument; ctx retains nesting. |

- [`db\document\bcon_append`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ecf1043a04a5c44)

  **Call form `bcon_append`:** variadic arguments require a finite typed specialization

  **C implementation:** [bson-bcon.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-929)

  Source: [bson-bcon.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-197) · [LMX description: databases_mongo_c_driver.lmx:1017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1017) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX description: databases_mongo_c_driver.lmx:1017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1017)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ecf1043a04a5c44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9b28f4e23744b63)

  **Call form `bcon_append_ctx`:** variadic arguments require a finite typed specialization

  **C implementation:** [bson-bcon.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-945)

  Source: [bson-bcon.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-199) · [LMX description: databases_mongo_c_driver.lmx:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1018) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX description: databases_mongo_c_driver.lmx:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1018)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9b28f4e23744b63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L9623)

  **Call shape [`bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L9623):**

  ```lm2
  db\document\mongo_c_driver\bcon_append_ctx_init(input_ctx)
  ```

  **C implementation:** [bson-bcon.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-970)

  Source: [bson-bcon.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-203) · [LMX adapter: db.lm2:9618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9618)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3166ceee6269c4db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1596)

  Append_ctx_va consumes the va_list until NULL is found, appending into bson as tokens are found. It can receive or return an in-progress bson object via the ctx param. It can also operate on the middle of a va_list, and so can be wrapped inside of another varargs function.

  **Call shape [`bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1596):**

  ```lm2
  db\document\mongo_c_driver\bcon_append_ctx_va(input_bson input_ctx input_va)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that passing in a va_list that isn't perferectly formatted for BCON
  ingestion will almost certainly result in undefined behavior

  The workflow relies on the passed ctx object, which holds a stack of bson
  objects, along with metadata (if the emedded layer is an array, and which
  element it is on if so).  We iterate, generating tokens from the va_list,
  until we reach an END token.  If any errors occur, we just blow up (the
  var_args stuff is already incredibly fragile to mistakes, and we have no way
  of introspecting, so just don't screw it up).

  There are also a few STACK_* macros in here which manipulate ctx that are
  defined up top.

  </details>

  **C implementation:** [bson-bcon.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-740)

  Source: [bson-bcon.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-721) · [bson-bcon.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-201) · [LMX adapter: db.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1275133e15cd605f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L9302)

  **Call shape [`bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L9302):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bool(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:67 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-67) · [LMX adapter: db.lm2:9296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9296) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:9296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9296)

  Source: [bson-bcon.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-67) · [LMX adapter: db.lm2:9296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9335836ba5ef2fc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L12792)

  **Call shape [`bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L12792):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bool_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:68 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-68) · [LMX adapter: db.lm2:12786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12786) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:12786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12786)

  Source: [bson-bcon.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-68) · [LMX adapter: db.lm2:12786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12786)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8b32f2574fce5fa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L9643)

  **Call shape [`bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L9643):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_iter_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:70 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-70) · [LMX adapter: db.lm2:9637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9637) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:9637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9637)

  Source: [bson-bcon.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-70) · [LMX adapter: db.lm2:9637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9637) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: db.lm2:9637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9637)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_83f1d34f4106adaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L9665)

  **Call shape [`bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L9665):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:53 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-53) · [LMX adapter: db.lm2:9659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9659) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:9659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9659)

  Source: [bson-bcon.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-53) · [LMX adapter: db.lm2:9659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9659) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:9659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9659)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6c214e969092815).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L1132)

  **Call shape [`bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L1132):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_type(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:69 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-69) · [LMX adapter: db.lm2:1126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1126) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1126)

  Source: [bson-bcon.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-69) · [LMX adapter: db.lm2:1126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9a1a45f368aa7c40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L9687)

  **Call shape [`bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L9687):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_bson_iter_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:71 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-71) · [LMX adapter: db.lm2:9681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9681) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:9681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9681)

  Source: [bson-bcon.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-71) · [LMX adapter: db.lm2:9681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9681) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: db.lm2:9681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9681)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ba80de4dd270c40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L9708)

  **Call shape [`bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L9708):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_bson_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:52 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-52) · [LMX adapter: db.lm2:9702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9702) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:9702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9702)

  Source: [bson-bcon.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-52) · [LMX adapter: db.lm2:9702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9702) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:9702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9702)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e3b4d78aedb6967e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L1153)

  **Call shape [`bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L1153):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_char_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:48 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-48) · [LMX adapter: db.lm2:1147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1147) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1147)

  Source: [bson-bcon.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-48) · [LMX adapter: db.lm2:1147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1147)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c199d417c8c57112).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1235)

  **Call shape [`bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1235):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_char_ptr_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:49 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-49) · [LMX adapter: db.lm2:1229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1229) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1229)

  Source: [bson-bcon.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-49) · [LMX adapter: db.lm2:1229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1229)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_979a1259bb22e72f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L9676)

  **Call shape [`bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L9676):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_decimal128_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:66 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-66) · [LMX adapter: db.lm2:9670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9670) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:9670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9670)

  Source: [bson-bcon.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-66) · [LMX adapter: db.lm2:9670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9670) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-129) · [LMX adapter: db.lm2:9670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9670)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bf21ba39aef3fc55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L9697)

  **Call shape [`bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L9697):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_oid_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:60 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-60) · [LMX adapter: db.lm2:9692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9692) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:9692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9692)

  Source: [bson-bcon.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-60) · [LMX adapter: db.lm2:9692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9692)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_132ed5c6477efd15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L12802)

  **Call shape [`bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L12802):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_oid_ptr_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:61 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-61) · [LMX adapter: db.lm2:12797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12797) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:12797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12797)

  Source: [bson-bcon.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-61) · [LMX adapter: db.lm2:12797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12797)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1ff30035e255e1e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L1246)

  **Call shape [`bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L1246):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_uint8_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:56 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-56) · [LMX adapter: db.lm2:1240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1240) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1240)

  Source: [bson-bcon.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-56) · [LMX adapter: db.lm2:1240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1240)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a0afdbe2da5ba995).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1257)

  **Call shape [`bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1257):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_uint8_ptr_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:57 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-57) · [LMX adapter: db.lm2:1251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1251) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1251)

  Source: [bson-bcon.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-57) · [LMX adapter: db.lm2:1251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1251)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1be354de664ff468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L1268)

  **Call shape [`bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L1268):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_double(input__t)
  ```

  <a id="worked-capi_5111e71aaf0ced66"></a>
  **LMX example · `bcon_ensure_double`**

  Measure how far the result of `bcon_ensure_double` lies from `reference`.

  ```lm2
  double: observed := db\document\mongo_c_driver\bcon_ensure_double(_t)
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [bson-bcon.h:50 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-50) · [LMX adapter: db.lm2:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1262) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1262)

  Source: [bson-bcon.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-50) · [LMX adapter: db.lm2:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1262)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5111e71aaf0ced66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L11796)

  **Call shape [`bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L11796):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_double_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:51 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-51) · [LMX adapter: db.lm2:11790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11790) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:11790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11790)

  Source: [bson-bcon.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-51) · [LMX adapter: db.lm2:11790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11790)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_10873d84532d3fbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L1336)

  **Call shape [`bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L1336):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int32(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:62 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-62) · [LMX adapter: db.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1330) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1330)

  Source: [bson-bcon.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-62) · [LMX adapter: db.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1330)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c482c138c50f52e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L11828)

  **Call shape [`bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L11828):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int32_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:63 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-63) · [LMX adapter: db.lm2:11822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11822) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:11822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11822)

  Source: [bson-bcon.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-63) · [LMX adapter: db.lm2:11822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11822)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9ebfa1d3d191dfed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L1347)

  **Call shape [`bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L1347):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int64(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:64 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-64) · [LMX adapter: db.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1341) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1341)

  Source: [bson-bcon.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-64) · [LMX adapter: db.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1341)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c3e4f37a6b15d5b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L11839)

  **Call shape [`bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L11839):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int64_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:65 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-65) · [LMX adapter: db.lm2:11833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11833) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:11833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11833)

  Source: [bson-bcon.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-65) · [LMX adapter: db.lm2:11833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11833)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1b36825a4a6e8099).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L1101)

  **Call shape [`bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L1101):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_subtype(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:54 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-54) · [LMX adapter: db.lm2:1095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1095) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:1095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1095)

  Source: [bson-bcon.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-54) · [LMX adapter: db.lm2:1095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1095)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b0a4fb6aeee82da1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L9654)

  **Call shape [`bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L9654):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_subtype_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:55 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-55) · [LMX adapter: db.lm2:9648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9648) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:9648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9648)

  Source: [bson-bcon.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-55) · [LMX adapter: db.lm2:9648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9648)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_16849c8d49f5a064).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L12904)

  **Call shape [`bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L12904):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_uint32(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:58 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-58) · [LMX adapter: db.lm2:12898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12898) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:12898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12898)

  Source: [bson-bcon.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-58) · [LMX adapter: db.lm2:12898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12898)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_638398ceee5e1d52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L12813)

  **Call shape [`bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L12813):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_uint32_ptr(input__t)
  ```

  **Implementation in header:** [bson-bcon.h:59 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-59) · [LMX adapter: db.lm2:12807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12807) · [macro body: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-38) · [LMX adapter: db.lm2:12807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12807)

  Source: [bson-bcon.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-59) · [LMX adapter: db.lm2:12807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12807)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_970cbae537939559).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6f3c47706d0bf320)

  **Call form `bcon_extract`:** variadic arguments require a finite typed specialization

  **C implementation:** [bson-bcon.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-910)

  Source: [bson-bcon.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-215) · [LMX description: databases_mongo_c_driver.lmx:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1045) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX description: databases_mongo_c_driver.lmx:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1045)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6f3c47706d0bf320).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac7180dff8ede5ab)

  **Call form `bcon_extract_ctx`:** variadic arguments require a finite typed specialization

  **C implementation:** [bson-bcon.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-958)

  Source: [bson-bcon.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-209) · [LMX description: databases_mongo_c_driver.lmx:1046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1046) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX description: databases_mongo_c_driver.lmx:1046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1046)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac7180dff8ede5ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L9632)

  **Call shape [`bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L9632):**

  ```lm2
  db\document\mongo_c_driver\bcon_extract_ctx_init(input_ctx)
  ```

  **C implementation:** [bson-bcon.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-903)

  Source: [bson-bcon.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-206) · [LMX adapter: db.lm2:9628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9628)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3caad6a9bd8aaaa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1614)

  extract_ctx_va consumes the va_list until NULL is found, extracting values as tokens are found. It can receive or return an in-progress bson object via the ctx param. It can also operate on the middle of a va_list, and so can be wrapped inside of another varargs function.

  **Call shape [`bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1614):**

  ```lm2
  db\document\mongo_c_driver\bcon_extract_ctx_va(input_bson input_ctx input_ap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that passing in a va_list that isn't perferectly formatted for BCON
  ingestion will almost certainly result in undefined behavior

  The workflow relies on the passed ctx object, which holds a stack of iterator
  objects, along with metadata (if the emedded layer is an array, and which
  element it is on if so).  We iterate, generating tokens from the va_list,
  until we reach an END token.  If any errors occur, we just blow up (the
  var_args stuff is already incredibly fragile to mistakes, and we have no way
  of introspecting, so just don't screw it up).

  There are also a few STACK_* macros in here which manipulate ctx that are
  defined up top.

  The function returns true if all tokens could be successfully matched, false
  otherwise.

  </details>

  **C implementation:** [bson-bcon.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-826)

  Source: [bson-bcon.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-804) · [bson-bcon.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-212) · [LMX adapter: db.lm2:1601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1601)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_40a1080a9434d99e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_va`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44605e1b2053e5b7)

  **Call form `bcon_extract_va`:** variadic arguments require a finite typed specialization

  Source: [bson-bcon.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-218) · [LMX description: databases_mongo_c_driver.lmx:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1049) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX description: databases_mongo_c_driver.lmx:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1049)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44605e1b2053e5b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5705ab69213b10d3)

  **Call form `bcon_new`:** variadic arguments require a finite typed specialization

  **C implementation:** [bson-bcon.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-978)

  Source: [bson-bcon.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-221) · [LMX description: databases_mongo_c_driver.lmx:1050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1050)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5705ab69213b10d3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L7103)

  **Call shape [`mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L7103):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_set_value(input_opt input_val)
  ```

  **C implementation:** [mongoc-optional.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=en#line-41)

  Source: [mongoc-optional.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=en#line-43) · [LMX adapter: db.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7097)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6c250905ece8cdd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L11112)

  **Call shape [`mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L11112):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_value(input_opt)
  ```

  **C implementation:** [mongoc-optional.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=en#line-34)

  Source: [mongoc-optional.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=en#line-40) · [LMX adapter: db.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11100)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2eb6b37f84f9ec31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-cursor"></a>
## Cursors and change streams

A cursor yields result documents one at a time. A change stream yields change events and a resume token. Cursor identifiers inside wire messages are a separate protocol representation.

| Arguments | Meaning and use |
| --- | --- |
| `cursor`, `rpc`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `cursor_id`, `server_id`, `cursor_ids`, `number_of_cursor_ids`, `batch_size`, `limit`, `max_await_time_ms` | Cursor/server identifiers and read limits: batch size, total limit and wait time in milliseconds. cursor_ids is accompanied by its element count. |
| `arg1`, `arg2`, `bson`, `reply`, `opts` | In mongoc_change_stream_next, arg1 is the change stream and arg2 receives the next BSON document reference. mongoc_cursor_next names these roles cursor and bson; the reading object retains document ownership. |

- [`db\document\mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L9967)

  Get the OP_GET_MORE cursorID field.

  **Call shape [`mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L9967):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_get_cursor_id(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_GET_MORE.

  </details>

  **C implementation:** [mcd-rpc.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2370)

  Source: [mcd-rpc.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-654) · [LMX adapter: db.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9961) · [mcd-rpc.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-658) · [LMX adapter: db.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9961)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9cbd518207d35b47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:658 (mongo_c_driver: mcd_rpc_op_get_more_get_cursor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-658) · [LMX adapter: db.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9961)

- [`db\document\mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2797)

  Set the OP_GET_MORE cursorID field.

  **Call shape [`mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2797):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_set_cursor_id(input_rpc input_cursor_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_GET_MORE.

  </details>

  **C implementation:** [mcd-rpc.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2402)

  Source: [mcd-rpc.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-672) · [LMX adapter: db.lm2:2789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2789) · [mcd-rpc.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-676) · [LMX adapter: db.lm2:2789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2789)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a321ea5b5b5d640c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:676 (mongo_c_driver: mcd_rpc_op_get_more_set_cursor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-676) · [LMX adapter: db.lm2:2789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2789)

- [`db\document\mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L9789)

  Get the OP_KILL_CURSORS cursorIDs field.

  **Call shape [`mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L9789):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_cursor_ids(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `NULL` if the OP_KILL_CURSORS numberOfCursorIDs field equals 0.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **C implementation:** [mcd-rpc.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2478)

  Source: [mcd-rpc.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-722) · [LMX adapter: db.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9783) · [mcd-rpc.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-728) · [LMX adapter: db.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9783)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a375380e90aa0669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:728 (mongo_c_driver: mcd_rpc_op_kill_cursors_get_cursor_ids)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-728) · [LMX adapter: db.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9783)

- [`db\document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L9915)

  Get the OP_KILL_CURSORS numberOfCursorIDs field.

  **Call shape [`mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L9915):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids(input_rpc)
  ```

  <a id="worked-capi_bdcaaefc777d41ad"></a>
  **LMX example · `mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`**

  Compare the result of `mcd_rpc_op_kill_cursors_get_number_of_cursor_ids` with a threshold of 16, including the boundary.

  ```lm2
  int32_t: measured := db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids(rpc)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **C implementation:** [mcd-rpc.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2470)

  Source: [mcd-rpc.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-716) · [LMX adapter: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9855) · [mcd-rpc.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-720) · [LMX adapter: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9855)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bdcaaefc777d41ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:720 (mongo_c_driver: mcd_rpc_op_kill_cursors_get_number_of_cursor_ids)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-720) · [LMX adapter: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9855)

- [`db\document\mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L2488)

  Set the OP_KILL_CURSORS cursorIDs field.

  **Call shape [`mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L2488):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_set_cursor_ids(input_rpc input_cursor_ids input_number_of_cursor_ids)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **C implementation:** [mcd-rpc.c:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2486)

  Source: [mcd-rpc.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-730) · [LMX adapter: db.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2477) · [mcd-rpc.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-734) · [LMX adapter: db.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2477)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e42d83d5e2d2a29f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:734 (mongo_c_driver: mcd_rpc_op_kill_cursors_set_cursor_ids)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-734) · [LMX adapter: db.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2477)

- [`db\document\mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L9973)

  Get the OP_REPLY cursorID field.

  **Call shape [`mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L9973):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_cursor_id(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2018)

  Source: [mcd-rpc.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-402) · [LMX adapter: db.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9961) · [mcd-rpc.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-406) · [LMX adapter: db.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9961)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_73c2f14ed675c859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:406 (mongo_c_driver: mcd_rpc_op_reply_get_cursor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-406) · [LMX adapter: db.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9961)

- [`db\document\mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2804)

  Set the OP_REPLY cursorID field.

  **Call shape [`mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2804):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_cursor_id(input_rpc input_cursor_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2066)

  Source: [mcd-rpc.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-442) · [LMX adapter: db.lm2:2789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2789) · [mcd-rpc.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-446) · [LMX adapter: db.lm2:2789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2789)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_933a3a354ba745df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:446 (mongo_c_driver: mcd_rpc_op_reply_set_cursor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-446) · [LMX adapter: db.lm2:2789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2789)

- [`db\document\mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L12025)

  **Call shape [`mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L12025):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_destroy(input_arg1)
  ```

  **C implementation:** [mongoc-change-stream.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-614)

  Source: [mongoc-change-stream.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=en#line-31) · [LMX adapter: db.lm2:12020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12020) · [mongoc-change-stream.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-614)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a6da18ef846a197).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L12016)

  **Call shape [`mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L12016):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_get_resume_token(input_arg1)
  ```

  **C implementation:** [mongoc-change-stream.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-463)

  Source: [mongoc-change-stream.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=en#line-34) · [LMX adapter: db.lm2:12010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12010) · [mongoc-change-stream.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-463)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2cf8f4211888c65e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L4016)

  **Call shape [`mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L4016):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_next(input_arg1 input_arg2)
  ```

  **C implementation:** [mongoc-change-stream.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-474)

  Source: [mongoc-change-stream.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=en#line-37) · [LMX adapter: db.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4007) · [mongoc-change-stream.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-474)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_500b74764a9d0fec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L10922)

  **Call shape [`mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L10922):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_clone(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1210)

  Source: [mongoc-cursor.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-38) · [LMX adapter: db.lm2:10916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10916) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:10916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10916)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ae917c5e04f92232).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L10912)

  **Call shape [`mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L10912):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_current(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1258)

  Source: [mongoc-cursor.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-59) · [LMX adapter: db.lm2:10906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10906) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:10906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10906)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1aff4b24371f71c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L12278)

  **Upstream usage excerpt:**

  ```c
        fprintf(stderr, "Cursor Failure: %s\n", error.message);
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

  **Call shape [`mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L12278):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_destroy(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-585)

  Source: [mongoc-cursor.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-41) · [LMX adapter: db.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12273) · [example-client.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7dc1af70a8fa6e64).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L10932)

  **Call shape [`mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L10932):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_batch_size(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1297)

  Source: [mongoc-cursor.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-65) · [LMX adapter: db.lm2:10926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10926) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:10926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10926)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a505cb0398891797).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_hint`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c61fab15c8dff43d)

  **Call form `mongoc_cursor_get_hint`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [mongoc-cursor.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-82) · [LMX description: databases_mongo_c_driver.lmx:2053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2053) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX description: databases_mongo_c_driver.lmx:2053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2053)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c61fab15c8dff43d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L6185)

  **Call shape [`mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L6185):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_host(input_cursor input_host)
  ```

  **C implementation:** [mongoc-cursor.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1183)

  Source: [mongoc-cursor.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-56) · [LMX adapter: db.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6178) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6178)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7c1bfcb4f2cfeeb1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L10896)

  **Call shape [`mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L10896):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_id(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1373)

  Source: [mongoc-cursor.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-88) · [LMX adapter: db.lm2:10890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10890) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:10890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10890)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_981992d8ec1cb0f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L10902)

  **Call shape [`mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L10902):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_limit(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1324)

  Source: [mongoc-cursor.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-71) · [LMX adapter: db.lm2:10890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10890) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:10890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10890)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ca5df3b7161f09be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L10938)

  **Call shape [`mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L10938):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_max_await_time_ms(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1393)

  Source: [mongoc-cursor.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-94) · [LMX adapter: db.lm2:10926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10926) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:10926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10926)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0be2c81fc54d5c28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10944)

  **Call shape [`mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10944):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_server_id(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1364)

  Source: [mongoc-cursor.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-85) · [LMX adapter: db.lm2:10926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10926) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:10926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10926)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_adda518f6eff2a32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L12269)

  **Call shape [`mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L12269):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_more(input_cursor)
  ```

  **C implementation:** [mongoc-cursor.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1168)

  Source: [mongoc-cursor.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-44) · [LMX adapter: db.lm2:12263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12263) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:12263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12263)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_49392133d438422f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L8004)

  **Call shape [`mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L8004):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_new_from_command_reply_with_opts(input_client input_reply input_opts)
  ```

  **C implementation:** [mongoc-cursor.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1408)

  Source: [mongoc-cursor.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-97) · [LMX adapter: db.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7992) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7992)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9cdad3175dde782e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L6199)

  **Upstream usage excerpt:**

  ```c
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */

  while (mongoc_cursor_next(cursor, &doc)) {
     str = bson_as_canonical_extended_json(doc, NULL);
     fprintf(stdout, "%s\n", str);
     bson_free(str);
  }

  if (mongoc_cursor_error(cursor, &error)) {
     fprintf(stderr, "Cursor Failure: %s\n", error.message);
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L6199):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_next(input_cursor input_bson)
  ```

  **C implementation:** [mongoc-cursor.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1080)

  Source: [mongoc-cursor.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-47) · [LMX adapter: db.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6190) · [example-client.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a57a185d111ebbbc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L6211)

  **Call shape [`mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L6211):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_batch_size(input_cursor input_batch_size)
  ```

  **C implementation:** [mongoc-cursor.c:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1267)

  Source: [mongoc-cursor.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-62) · [LMX adapter: db.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6204) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6204)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fdaebfc2ff2c9d99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_hint`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b3a0ea05905e46c)

  **Call form `mongoc_cursor_set_hint`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [mongoc-cursor.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-75) · [LMX description: databases_mongo_c_driver.lmx:2063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2063) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX description: databases_mongo_c_driver.lmx:2063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2063)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b3a0ea05905e46c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L6142)

  **Call shape [`mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L6142):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_limit(input_cursor input_limit)
  ```

  **C implementation:** [mongoc-cursor.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1306)

  Source: [mongoc-cursor.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-68) · [LMX adapter: db.lm2:6134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6134) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:6134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_469220f7448f310e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6223)

  **Call shape [`mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6223):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_max_await_time_ms(input_cursor input_max_await_time_ms)
  ```

  **C implementation:** [mongoc-cursor.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1382)

  Source: [mongoc-cursor.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-91) · [LMX adapter: db.lm2:6215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6215) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:6215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6215)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_34b79c3fdea1850e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L6235)

  **Call shape [`mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L6235):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_server_id(input_cursor input_server_id)
  ```

  **C implementation:** [mongoc-cursor.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1343)

  Source: [mongoc-cursor.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-78) · [LMX adapter: db.lm2:6227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6227) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:6227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6227)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4d68f693a436a0f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-files"></a>
## Streaming file storage

GridFS stores file chunks in MongoDB collections. Upload and download streams transfer bytes, while file objects expose names, sizes and metadata; complete streams and release objects explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `file`, `gridfs`, `bucket`, `db`, `stream`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `opts`, `file_id`, `filename`, `filter`, `opt`, `source`, `iov`, `iovcnt` | A file identifier/name, GridFS filter or transfer source/destination. iov is an array of buffers, and iovcnt is its length. |
| `timeout_msec`, `min_bytes`, `delta`, `whence` | Wait limit in milliseconds and minimum read size. delta and whence specify a file-position change. |

- [`db\document\mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L5005)

  --------------------------------------------------------------------------

  **Result:** A newly allocated mongoc_gridfs_t that should be freed with
  mongoc_gridfs_destroy().

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L5005):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_gridfs(input_client input_db input_prefix input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_client_get_gridfs --

  This function returns a newly allocated collection structure.

  should be the name of the database, such as "test".

  optional prefix for GridFS collection names, or NULL. Default
  is "fs", thus the default collection names for GridFS are "fs.files"
  and "fs.chunks".

  </details>

  **C implementation:** [mongoc-client.c:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1465)

  Source: [mongoc-client.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1441) · [mongoc-client.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-189) · [LMX adapter: db.lm2:4989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4989)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7222ee84bb09a0bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L12675)

  **Call shape [`mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L12675):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_abort_upload(input_stream)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-537)

  Source: [mongoc-gridfs-bucket.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-93) · [LMX adapter: db.lm2:12670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12670)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9240bcd11752087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L6790)

  **Call shape [`mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L6790):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_delete_by_id(input_bucket input_file_id input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-445)

  Source: [mongoc-gridfs-bucket.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-80) · [LMX adapter: db.lm2:6779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6779) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6779)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_074f7f2fa914db63).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L12334)

  **Call shape [`mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L12334):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_destroy(input_bucket)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-526)

  Source: [mongoc-gridfs-bucket.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-90) · [LMX adapter: db.lm2:12330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12330)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b1af96c26e84e076).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L6823)

  **Call shape [`mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L6823):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_download_to_stream(input_bucket input_file_id input_destination input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-409)

  Source: [mongoc-gridfs-bucket.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-74) · [LMX adapter: db.lm2:6810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6810) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6810)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4543e49d1f3b8355).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L6730)

  **Call shape [`mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L6730):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_find(input_bucket input_filter input_opts)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-487)

  Source: [mongoc-gridfs-bucket.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-83) · [LMX adapter: db.lm2:6719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6719) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6719)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_721940f1fe5c15ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L6515)

  **Call shape [`mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L6515):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_new(input_db input_opts input_read_prefs input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-84)

  Source: [mongoc-gridfs-bucket.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-33) · [LMX adapter: db.lm2:6500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6500) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=en#line-36) · [LMX adapter: db.lm2:6500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6500)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7271c869d508151d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L6805)

  **Call shape [`mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L6805):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_download_stream(input_bucket input_file_id input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-334)

  Source: [mongoc-gridfs-bucket.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-69) · [LMX adapter: db.lm2:6794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6794) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6794)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfa2f9d0eca53938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L6691)

  **Call shape [`mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L6691):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_upload_stream(input_bucket input_filename input_opts input_file_id input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-210)

  Source: [mongoc-gridfs-bucket.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-39) · [LMX adapter: db.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6675) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6675)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4469e4cb939ea5cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6751)

  **Call shape [`mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6751):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_upload_stream_with_id(input_bucket input_file_id input_filename input_opts input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-163)

  Source: [mongoc-gridfs-bucket.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-46) · [LMX adapter: db.lm2:6735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6735) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6735)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d367139cff878870).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6714)

  **Call shape [`mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6714):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_upload_from_stream(input_bucket input_filename input_source input_opts input_file_id input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-299)

  Source: [mongoc-gridfs-bucket.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-53) · [LMX adapter: db.lm2:6696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6696) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6696)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8cd1d44264c05f13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6774)

  **Call shape [`mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6774):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_upload_from_stream_with_id(input_bucket input_file_id input_filename input_source input_opts input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-242)

  Source: [mongoc-gridfs-bucket.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-61) · [LMX adapter: db.lm2:6756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6756) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6756)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b321167ad91f818c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L7064)

  create an empty gridfs file

  **Call shape [`mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L7064):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_create_file(input_gridfs input_opt)
  ```

  **C implementation:** [mongoc-gridfs.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-297)

  Source: [mongoc-gridfs.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-295) · [mongoc-gridfs.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-41) · [LMX adapter: db.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7055)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_91a8c83dfb280e14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L7080)

  create a gridfs file from a stream

  **Call shape [`mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L7080):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_create_file_from_stream(input_gridfs input_stream input_opt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The stream is fully consumed in creating the file

  </details>

  **C implementation:** [mongoc-gridfs.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-245)

  Source: [mongoc-gridfs.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-240) · [mongoc-gridfs.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-37) · [LMX adapter: db.lm2:7069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7069)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_320b9d92fb824ce3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12460)

  **Call shape [`mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12460):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_destroy(input_gridfs)
  ```

  **C implementation:** [mongoc-gridfs.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-162)

  Source: [mongoc-gridfs.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-59) · [LMX adapter: db.lm2:12456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12456)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_083960b873e908e7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L7013)

  **Call shape [`mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L7013):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_drop(input_gridfs input_error)
  ```

  **C implementation:** [mongoc-gridfs.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-141)

  Source: [mongoc-gridfs.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-56) · [LMX adapter: db.lm2:7005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7005) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:7005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7005)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dde95060a4c760a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L12436)

  **Call shape [`mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L12436):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_destroy(input_file)
  ```

  **C implementation:** [mongoc-gridfs-file.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-371)

  Source: [mongoc-gridfs-file.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-89) · [LMX adapter: db.lm2:12432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a8890d316e962de4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L12414)

  **Call shape [`mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L12414):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_aliases(input_file)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-105) · [macro body: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-82)

  Source: [mongoc-gridfs-file.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-56) · [LMX adapter: db.lm2:12409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12409)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5459f896d947df57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L12381)

  **Call shape [`mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L12381):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_chunk_size(input_file)
  ```

  **C implementation:** [mongoc-gridfs-file.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-1104)

  Source: [mongoc-gridfs-file.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-66) · [LMX adapter: db.lm2:12376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12376)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2a60a3189ee30421).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L12362)

  **Call shape [`mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L12362):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_content_type(input_file)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-104) · [macro body: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-68)

  Source: [mongoc-gridfs-file.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-55) · [LMX adapter: db.lm2:12357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12357)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e3d8c5f8d24b7b58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L12367)

  **Call shape [`mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L12367):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_filename(input_file)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-103) · [macro body: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-68)

  Source: [mongoc-gridfs-file.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-54) · [LMX adapter: db.lm2:12357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12357)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de491205046ce7f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_id`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9c30f564c89aaac)

  **Call form `mongoc_gridfs_file_get_id`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [mongoc-gridfs-file.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-1088)

  Source: [mongoc-gridfs-file.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-60) · [LMX description: databases_mongo_c_driver.lmx:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2147)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9c30f564c89aaac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L12390)

  **Call shape [`mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L12390):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_length(input_file)
  ```

  **C implementation:** [mongoc-gridfs-file.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-1096)

  Source: [mongoc-gridfs-file.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-63) · [LMX adapter: db.lm2:12385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12385)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f651570d237791e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L12372)

  **Call shape [`mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L12372):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_md5(input_file)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-102) · [macro body: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-68)

  Source: [mongoc-gridfs-file.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-53) · [LMX adapter: db.lm2:12357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12357)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_022a8254e0c0a000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L12419)

  **Call shape [`mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L12419):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_metadata(input_file)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-106) · [macro body: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-82)

  Source: [mongoc-gridfs-file.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-57) · [LMX adapter: db.lm2:12409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12409)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4b65a8c2d722e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L12395)

  **Call shape [`mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L12395):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_upload_date(input_file)
  ```

  **C implementation:** [mongoc-gridfs-file.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-1112)

  Source: [mongoc-gridfs-file.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-69) · [LMX adapter: db.lm2:12385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12385)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4c77e646154dffd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L12352)

  **Call shape [`mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L12352):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_list_destroy(input_list)
  ```

  **C implementation:** [mongoc-gridfs-file-list.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=en#line-120)

  Source: [mongoc-gridfs-file-list.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=en#line-37) · [LMX adapter: db.lm2:12348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12348)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3384d46db5ada6c9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L12344)

  **Call shape [`mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L12344):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_list_next(input_list)
  ```

  **C implementation:** [mongoc-gridfs-file-list.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=en#line-93)

  Source: [mongoc-gridfs-file-list.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=en#line-35) · [LMX adapter: db.lm2:12339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12339)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fd88a7b37d238cb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L6970)

  readv against a gridfs file timeout_msec is unused

  **Call shape [`mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L6970):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_readv(input_file input_iov input_iovcnt input_min_bytes input_timeout_msec)
  ```

  **C implementation:** [mongoc-gridfs-file.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-432)

  Source: [mongoc-gridfs-file.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-429) · [mongoc-gridfs-file.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-74) · [LMX adapter: db.lm2:6956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6956)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c00fe38b0b00cc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L6898)

  **Call shape [`mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L6898):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_remove(input_file input_error)
  ```

  **C implementation:** [mongoc-gridfs-file.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-1120)

  Source: [mongoc-gridfs-file.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-95) · [LMX adapter: db.lm2:6883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6883) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6883)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de51d37abf98a933).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L12405)

  save a gridfs file

  **Call shape [`mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L12405):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_save(input_file)
  ```

  <a id="worked-capi_bd2c6530f2e16e42"></a>
  **LMX example · `mongoc_gridfs_file_save`**

  Record the answer from `mongoc_gridfs_file_save` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_gridfs_file_save(file)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-gridfs-file.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-130)

  Source: [mongoc-gridfs-file.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-128) · [mongoc-gridfs-file.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-86) · [LMX adapter: db.lm2:12399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12399)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd2c6530f2e16e42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L6878)

  mongoc_gridfs_file_seek:

  **Result:** 0 on success.
  -1 on error, and errno set to indicate the error.

  **Call shape [`mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L6878):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_seek(input_file input_delta input_whence)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Adjust the file position pointer in `file` by `delta`, starting from the
  position `whence`. The `whence` argument is interpreted as in fseek(2):

  SEEK_SET    Set the position relative to the start of the file.
  SEEK_CUR    Move `delta` from the current file position.
  SEEK_END    Move `delta` from the end-of-file.

  Parameters:

  </details>

  **C implementation:** [mongoc-gridfs-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-991)

  Source: [mongoc-gridfs-file.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-959) · [mongoc-gridfs-file.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-77) · [LMX adapter: db.lm2:6864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6864)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e863845ad338e6bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L6910)

  **Call shape [`mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L6910):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_aliases(input_file input_bson)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-105) · [macro body: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-82)

  Source: [mongoc-gridfs-file.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-56) · [LMX adapter: db.lm2:6903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6903) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6903)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1ebaf24f54e09fd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L6847)

  **Call shape [`mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L6847):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_content_type(input_file input_str)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-104) · [macro body: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-68)

  Source: [mongoc-gridfs-file.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-55) · [LMX adapter: db.lm2:6841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_235f3847a018f1bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L6853)

  **Call shape [`mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L6853):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_filename(input_file input_str)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-103) · [macro body: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-68)

  Source: [mongoc-gridfs-file.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-54) · [LMX adapter: db.lm2:6841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9b13a01392db0aff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L6934)

  mongoc_gridfs_file_set_id:

  **Call shape [`mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L6934):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_id(input_file input_id input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the user can set the files_id to an id of any type. Must be called before
  mongoc_gridfs_file_save.

  </details>

  **C implementation:** [mongoc-gridfs-file.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-117)

  Source: [mongoc-gridfs-file.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-108) · [mongoc-gridfs-file.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-83) · [LMX adapter: db.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6922)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a1343593185949e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L6859)

  **Call shape [`mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L6859):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_md5(input_file input_str)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-102) · [macro body: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-68)

  Source: [mongoc-gridfs-file.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-53) · [LMX adapter: db.lm2:6841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_90e335749ff488bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L6917)

  **Call shape [`mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L6917):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_metadata(input_file input_bson)
  ```

  **Macro-generated implementation:** [mongoc-gridfs-file.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-106) · [macro body: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-82)

  Source: [mongoc-gridfs-file.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-57) · [LMX adapter: db.lm2:6903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6903) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:6903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6903)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c42b821de8ce9359).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L12428)

  **Call shape [`mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L12428):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_tell(input_file)
  ```

  **C implementation:** [mongoc-gridfs-file.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-1064)

  Source: [mongoc-gridfs-file.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-80) · [LMX adapter: db.lm2:12423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12423)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7638b1a76cb86438).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L6951)

  writev against a gridfs file timeout_msec is unused

  **Call shape [`mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L6951):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_writev(input_file input_iov input_iovcnt input_timeout_msec)
  ```

  **C implementation:** [mongoc-gridfs-file.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-500)

  Source: [mongoc-gridfs-file.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-497) · [mongoc-gridfs-file.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-72) · [LMX adapter: db.lm2:6939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6939)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02abac9502156dd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L7000)

  find a single gridfs file by filename

  **Call shape [`mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L7000):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_one_by_filename(input_gridfs input_filename input_error)
  ```

  **C implementation:** [mongoc-gridfs.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-222)

  Source: [mongoc-gridfs.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-220) · [mongoc-gridfs.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-52) · [LMX adapter: db.lm2:6989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6989)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9e51e273062c524f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7050)

  find a single gridfs file

  **Call shape [`mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7050):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_one_with_opts(input_gridfs input_filter input_opts input_error)
  ```

  **C implementation:** [mongoc-gridfs.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-189)

  Source: [mongoc-gridfs.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-187) · [mongoc-gridfs.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-48) · [LMX adapter: db.lm2:7035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7035)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_32731cef5b4629d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7030)

  find all matching gridfs files

  **Call shape [`mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7030):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_with_opts(input_gridfs input_filter input_opts)
  ```

  **C implementation:** [mongoc-gridfs.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-181)

  Source: [mongoc-gridfs.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-179) · [mongoc-gridfs.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-44) · [LMX adapter: db.lm2:7018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7018)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8dcf2ee906015526).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L12446)

  **Call shape [`mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L12446):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_get_chunks(input_gridfs)
  ```

  **C implementation:** [mongoc-gridfs.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-320)

  Source: [mongoc-gridfs.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-65) · [LMX adapter: db.lm2:12441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12441)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f2234f87b77b429c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L12452)

  accessor functions for collections

  **Call shape [`mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L12452):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_get_files(input_gridfs)
  ```

  **C implementation:** [mongoc-gridfs.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-312)

  Source: [mongoc-gridfs.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-310) · [mongoc-gridfs.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-62) · [LMX adapter: db.lm2:12441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12441)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f388a19506fedf40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6985)

  **Call shape [`mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6985):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_remove_by_filename(input_gridfs input_filename input_error)
  ```

  **C implementation:** [mongoc-gridfs.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=en#line-329)

  Source: [mongoc-gridfs.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=en#line-68) · [LMX adapter: db.lm2:6975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6975) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6975)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_380cd369d5b0f655).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_gridfs_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_64f41dce47923f0a)

  **Call form `mongoc_stream_gridfs_new`:** the extracted source declaration is unresolved

  **C implementation:** [mongoc-stream-gridfs.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-gridfs.c&lang=en#line-162)

  Source: [mongoc-stream-gridfs.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-gridfs.h&lang=en#line-33) · [LMX description: databases_mongo_c_driver.lmx:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_64f41dce47923f0a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-unicode"></a>
## Unicode and text normalization

utf8proc decodes UTF-8, classifies code points and normalizes text. NFC and NFD differ in composition; NFKC and NFKD additionally apply compatibility mappings.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `strlen`, `buffer`, `bufsize`, `length`, `dst`, `dstptr` | Input text with its length and storage for converted text/code points. utf8proc UTF-8 lengths count bytes; UTF-32 buffer lengths count code points. |
| `codepoint`, `options`, `c`, `codepoint1`, `codepoint2`, `custom_func`, `custom_data`, `state` | Code points, conversion flags and boundary-detection state. custom_func receives a code point and custom_data for a custom mapping. |

- [`db\document\utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L11756)

  NFC normalization (`UTF8PROC_COMPOSE`).

  **Call shape [`utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L11756):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFC(input_str)
  ```

  **C implementation:** [utf8proc.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-812)

  Source: [utf8proc.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-783) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749) · [utf8proc.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-784) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_329171859d0f692b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L11763)

  NFD normalization (`UTF8PROC_DECOMPOSE`).

  **Call shape [`utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L11763):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFD(input_str)
  ```

  **C implementation:** [utf8proc.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-805)

  Source: [utf8proc.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-781) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749) · [utf8proc.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-782) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8fd4fdb0a0bf56e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L11770)

  NFKC normalization (`UTF8PROC_COMPOSE` and `UTF8PROC_COMPAT`).

  **Call shape [`utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L11770):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKC(input_str)
  ```

  **C implementation:** [utf8proc.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-826)

  Source: [utf8proc.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-787) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749) · [utf8proc.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-788) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_47457c8313e2a3e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L11778)

  NFKC_Casefold normalization (`UTF8PROC_COMPOSE` and `UTF8PROC_COMPAT` and `UTF8PROC_CASEFOLD` and `UTF8PROC_IGNORE`).

  **Call shape [`utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L11778):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKC_Casefold(input_str)
  ```

  **C implementation:** [utf8proc.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-833)

  Source: [utf8proc.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-789) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749) · [utf8proc.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-793) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6251c380104a17be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L11785)

  NFKD normalization (`UTF8PROC_DECOMPOSE` and `UTF8PROC_COMPAT`).

  **Call shape [`utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L11785):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKD(input_str)
  ```

  **C implementation:** [utf8proc.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-819)

  Source: [utf8proc.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-785) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749) · [utf8proc.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-786) · [LMX adapter: db.lm2:11749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11749)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b07ea85172dd134f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L13020)

  Return the Unicode category for the codepoint (one of the utf8proc_category_t constants.)

  **Call shape [`utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L13020):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_category(input_codepoint)
  ```

  **C implementation:** [utf8proc.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-439)

  Source: [utf8proc.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-723) · [LMX adapter: db.lm2:13014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-13014) · [utf8proc.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-727) · [LMX adapter: db.lm2:13014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-13014)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b319f83b739af18b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L13030)

  Return the two-letter (nul-terminated) Unicode category string for the codepoint (e.g. `"Lu"` or `"Co"`).

  **Call shape [`utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L13030):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_category_string(input_codepoint)
  ```

  **C implementation:** [utf8proc.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-443)

  Source: [utf8proc.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-729) · [LMX adapter: db.lm2:13024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-13024) · [utf8proc.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-733) · [LMX adapter: db.lm2:13024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-13024)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_47e9acee088f5550).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L12992)

  Given a codepoint, return a character width analogous to `wcwidth(codepoint)`, except that a width of 0 is returned for non-printable codepoints instead of -1 as in `wcwidth`.

  **Call shape [`utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L12992):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_charwidth(input_codepoint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  return a character width analogous to wcwidth (except portable and
  hopefully less buggy than most system wcwidth functions).

  note:
  If you want to check for particular types of non-printable characters,
  (analogous to `isprint` or `iscntrl`), use utf8proc_category().

  </details>

  **C implementation:** [utf8proc.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-431)

  Source: [utf8proc.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-429) · [utf8proc.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-705) · [LMX adapter: db.lm2:12985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12985)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_24562ebef5ccc4c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L13002)

  Given a codepoint, return whether it has East Asian width class A (Ambiguous)

  **Call shape [`utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L13002):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_charwidth_ambiguous(input_codepoint)
  ```

  <a id="worked-capi_5ba8a95f36fa0c7f"></a>
  **LMX example · `utf8proc_charwidth_ambiguous`**

  Collect the inputs of `utf8proc_charwidth_ambiguous` in one method description.

  ```lm2
  ReadUtf8procCharwidthAmbiguous:
      db\document\mongo_c_driver\utf8proc_int32_t: codepoint
      return: db\document\mongo_c_driver\UTF8PROC_DLLEXPORT_utf8proc_bool
      run:
          return: db\document\mongo_c_driver\utf8proc_charwidth_ambiguous(codepoint)
  ```

  Calling `run` yields a `UTF8PROC_DLLEXPORT_utf8proc_bool` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Codepoints with this property are considered to have charwidth 1 (if they are printable)
  but some East Asian fonts render them as double width.

  </details>

  **C implementation:** [utf8proc.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-435)

  Source: [utf8proc.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-715) · [LMX adapter: db.lm2:12996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12996) · [utf8proc.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-721) · [LMX adapter: db.lm2:12996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12996)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ba8a95f36fa0c7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L13010)

  Check if a codepoint is valid (regardless of whether it has been assigned a value by the current Unicode standard).

  **Result:** 1 if the given `codepoint` is valid and otherwise return 0.

  **Call shape [`utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L13010):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_codepoint_valid(input_codepoint)
  ```

  **C implementation:** [utf8proc.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-173)

  Source: [utf8proc.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-483) · [LMX adapter: db.lm2:12996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12996) · [utf8proc.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-489) · [LMX adapter: db.lm2:12996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12996)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b9f1ff32f311b790).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2247)

  The same as utf8proc_decompose_char(), but acts on a whole UTF-8 string and orders the decomposed sequences correctly.

  **Call shape [`utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2247):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose(input_str input_strlen input_buffer input_bufsize input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the `UTF8PROC_NULLTERM` flag in `options` is set, processing
  will be stopped, when a NULL byte is encountered, otherwise `strlen`
  bytes are processed.  The result (in the form of 32-bit unicode
  codepoints) is written into the buffer being pointed to by
  `buffer` (which must contain at least `bufsize` entries).  In case of
  success, the number of codepoints written is returned; in case of an
  error, a negative error code is returned (utf8proc_errmsg()).
  See utf8proc_decompose_custom() to supply additional transformations.

  If the number of written codepoints would be bigger than `bufsize`, the
  required buffer size is returned, while the buffer will be overwritten with
  undefined data.

  </details>

  **C implementation:** [utf8proc.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-540)

  Source: [utf8proc.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-555) · [LMX adapter: db.lm2:2230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2230) · [utf8proc.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-572) · [LMX adapter: db.lm2:2230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2230)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3ec442a5f22dfbbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L8088)

  Decompose a codepoint into an array of codepoints.

  **Result:** In case of success, the number of codepoints written is returned; in case
  of an error, a negative error code is returned (utf8proc_errmsg()).

  **Call shape [`utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L8088):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose_char(input_codepoint input_dst input_bufsize input_options input_last_boundclass)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the number of written codepoints would be bigger than `bufsize`, the
  required buffer size is returned, while the buffer will be overwritten with
  undefined data.

  </details>

  **C implementation:** [utf8proc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-452)

  Source: [utf8proc.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-516) · [LMX adapter: db.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8061) · [utf8proc.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-550) · [LMX adapter: db.lm2:8061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8061)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a47074aea67ce536).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2275)

  The same as utf8proc_decompose(), but also takes a `custom_func` mapping function that is called on each codepoint in `str` before any other transformations (along with a `custom_data` pointer that is passed through to `custom_func`). The `custom_func` argument is ignored if it is `NULL`. See also utf8proc_map_custom().

  **Call shape [`utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2275):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose_custom(input_str input_strlen input_buffer input_bufsize input_options input_custom_func input_custom_data)
  ```

  **C implementation:** [utf8proc.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-547)

  Source: [utf8proc.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-577) · [LMX adapter: db.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2252) · [utf8proc.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-583) · [LMX adapter: db.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2252)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2112c6517444a5da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L8102)

  Encodes the codepoint as an UTF-8 string in the byte array pointed to by `dst`. This array must be at least 4 bytes long.

  **Call shape [`utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L8102):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_encode_char(input_codepoint input_dst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In case of success the number of bytes written is returned, and
  otherwise 0 is returned.

  This function does not check whether `codepoint` is valid Unicode.

  </details>

  **C implementation:** [utf8proc.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-177)

  Source: [utf8proc.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-491) · [LMX adapter: db.lm2:8093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8093) · [utf8proc.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-500) · [LMX adapter: db.lm2:8093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8093)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a5b5766b590ec912).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L13073)

  Returns an informative error string for the given utf8proc error code (e.g. the error codes returned by utf8proc_map()).

  **Call shape [`utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L13073):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_errmsg(input_errcode)
  ```

  **C implementation:** [utf8proc.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-107)

  Source: [utf8proc.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-465) · [LMX adapter: db.lm2:13066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-13066) · [utf8proc.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-469) · [LMX adapter: db.lm2:13066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-13066)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5b0a2f11be4ecc20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L13041)

  Look up the properties for a given codepoint.

  **Result:** A pointer to a (constant) struct containing information about
  the codepoint.

  **Call shape [`utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L13041):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_get_property(input_codepoint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the codepoint is unassigned or invalid, a pointer to a special struct is
  returned in which `category` is 0 (`UTF8PROC_CATEGORY_CN`).

  </details>

  **C implementation:** [utf8proc.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-242)

  Source: [utf8proc.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-502) · [LMX adapter: db.lm2:13034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-13034) · [utf8proc.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-514) · [LMX adapter: db.lm2:13034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-13034)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_187f01fc52e41d80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L12981)

  Same as utf8proc_grapheme_break_stateful(), except without support for the Unicode 9 additions to the algorithm. Supported for legacy reasons.

  **Call shape [`utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L12981):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_grapheme_break(input_codepoint1 input_codepoint2)
  ```

  **C implementation:** [utf8proc.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-358)

  Source: [utf8proc.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-664) · [LMX adapter: db.lm2:12970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12970) · [utf8proc.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-668) · [LMX adapter: db.lm2:12970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12970)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_29ed428e05813d8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L8121)

  Given a pair of consecutive codepoints, return whether a grapheme break is permitted between them (as defined by the extended grapheme clusters in UAX#29).

  **Call shape [`utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L8121):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_grapheme_break_stateful(input_codepoint1 input_codepoint2 input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: If the state parameter is used, `utf8proc_grapheme_break_stateful` must
  be called IN ORDER on ALL potential breaks in a string.  However, it
  is safe to reset the state to zero after a grapheme break.

  </details>

  **C implementation:** [utf8proc.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-345)

  Source: [utf8proc.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-644) · [LMX adapter: db.lm2:8107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8107) · [utf8proc.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-661) · [LMX adapter: db.lm2:8107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8107)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8773e77c0554808).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L12935)

  Given a codepoint `c`, return `1` if the codepoint corresponds to a lower-case character and `0` otherwise.

  **Call shape [`utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L12935):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_islower(input_c)
  ```

  **C implementation:** [utf8proc.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-417)

  Source: [utf8proc.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-693) · [LMX adapter: db.lm2:12929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12929) · [utf8proc.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-697) · [LMX adapter: db.lm2:12929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12929)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b1f4d3728d6f9ef8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L12941)

  Given a codepoint `c`, return `1` if the codepoint corresponds to an upper-case character and `0` otherwise.

  **Call shape [`utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L12941):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_isupper(input_c)
  ```

  **C implementation:** [utf8proc.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-423)

  Source: [utf8proc.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-699) · [LMX adapter: db.lm2:12929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12929) · [utf8proc.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-703) · [LMX adapter: db.lm2:12929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12929)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_abee0fd94a657bd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2292)

  Reads a single codepoint from the UTF-8 sequence being pointed to by `str`. The maximum number of bytes read is `strlen`, unless `strlen` is negative (in which case up to 4 bytes are read).

  **Call shape [`utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2292):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_iterate(input_str input_strlen input_codepoint_ref)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a valid codepoint could be read, it is stored in the variable
  pointed to by `codepoint_ref`, otherwise that variable will be set to -1.
  In case of success, the number of bytes read is returned; otherwise, a
  negative error code is returned.

  </details>

  **C implementation:** [utf8proc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-125)

  Source: [utf8proc.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-471) · [LMX adapter: db.lm2:2280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2280) · [utf8proc.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-481) · [LMX adapter: db.lm2:2280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2280)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a828f1829fc736ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2225)

  Maps the given UTF-8 string pointed to by `str` to a new UTF-8 string, allocated dynamically by `malloc` and returned via `dstptr`.

  **Call shape [`utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2225):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_map(input_str input_strlen input_dstptr input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the `UTF8PROC_NULLTERM` flag in the `options` field is set,
  the length is determined by a NULL terminator, otherwise the
  parameter `strlen` is evaluated to determine the string length, but
  in any case the result will be NULL terminated (though it might
  contain NULL characters with the string if `str` contained NULL
  characters). Other flags in the `options` field are passed to the
  functions defined above, and regarded as described.  See also
  utf8proc_map_custom() to supply a custom codepoint transformation.

  In case of success the length of the new string is returned,
  otherwise a negative error code is returned.

  note: The memory of the new UTF-8 string will have been allocated
  with `malloc`, and should therefore be deallocated with `free`.

  note: `utf8proc_map` simply calls `utf8proc_decompose` followed by `utf8proc_reencode`,
  and applications requiring greater control over memory allocation should instead call
  those two functions directly.

  </details>

  **C implementation:** [utf8proc.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-769)

  Source: [utf8proc.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-735) · [LMX adapter: db.lm2:2210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2210) · [utf8proc.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-758) · [LMX adapter: db.lm2:2210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2210)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_155562dce25c9461).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2205)

  Like utf8proc_map(), but also takes a `custom_func` mapping function that is called on each codepoint in `str` before any other transformations (along with a `custom_data` pointer that is passed through to `custom_func`). The `custom_func` argument is ignored if it is `NULL`.

  **Call shape [`utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2205):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_map_custom(input_str input_strlen input_dstptr input_options input_custom_func input_custom_data)
  ```

  **C implementation:** [utf8proc.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-775)

  Source: [utf8proc.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-762) · [LMX adapter: db.lm2:2184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2184) · [utf8proc.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-768) · [LMX adapter: db.lm2:2184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2184)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_274a03dab3fd4ce4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L8040)

  Normalizes the sequence of `length` codepoints pointed to by `buffer` in-place (i.e., the result is also stored in `buffer`).

  **Result:** In case of success, the length (in codepoints) of the normalized UTF-32 string is
  returned; otherwise, a negative error code is returned (utf8proc_errmsg()).

  **Call shape [`utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L8040):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_normalize_utf32(input_buffer input_length input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The entries of the array pointed to by `str` have to be in the
  range `0x0000` to `0x10FFFF`. Otherwise, the program might crash!

  </details>

  **C implementation:** [utf8proc.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-624)

  Source: [utf8proc.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-589) · [LMX adapter: db.lm2:8022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8022) · [utf8proc.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-612) · [LMX adapter: db.lm2:8022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8022)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_04e23a11d7a45f9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L8056)

  Reencodes the sequence of `length` codepoints pointed to by `buffer` UTF-8 data in-place (i.e., the result is also stored in `buffer`). Can optionally normalize the UTF-32 sequence prior to UTF-8 conversion.

  **Result:** In case of success, the length (in bytes) of the resulting nul-terminated
  UTF-8 string is returned; otherwise, a negative error code is returned
  (utf8proc_errmsg()).

  **Call shape [`utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L8056):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_reencode(input_buffer input_length input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The amount of free space pointed to by `buffer` must
  exceed the amount of the input data by one byte, and the
  entries of the array pointed to by `str` have to be in the
  range `0x0000` to `0x10FFFF`. Otherwise, the program might crash!

  </details>

  **C implementation:** [utf8proc.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-745)

  Source: [utf8proc.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-614) · [LMX adapter: db.lm2:8022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8022) · [utf8proc.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-642) · [LMX adapter: db.lm2:8022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8022)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d12adc8ee9c004cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L12952)

  Given a codepoint `c`, return the codepoint of the corresponding lower-case character, if any; otherwise (if there is no lower-case variant, or if `c` is not a valid codepoint) return `c`.

  **Call shape [`utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L12952):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_tolower(input_c)
  ```

  **C implementation:** [utf8proc.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-399)

  Source: [utf8proc.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-672) · [LMX adapter: db.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12945) · [utf8proc.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-677) · [LMX adapter: db.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12945)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b78ca6b49158731e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L12959)

  Given a codepoint `c`, return the codepoint of the corresponding title-case character, if any; otherwise (if there is no title-case variant, or if `c` is not a valid codepoint) return `c`.

  **Call shape [`utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L12959):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_totitle(input_c)
  ```

  **C implementation:** [utf8proc.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-411)

  Source: [utf8proc.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-686) · [LMX adapter: db.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12945) · [utf8proc.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-691) · [LMX adapter: db.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12945)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5fcf02370ae7a758).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L12966)

  Given a codepoint `c`, return the codepoint of the corresponding upper-case character, if any; otherwise (if there is no upper-case variant, or if `c` is not a valid codepoint) return `c`.

  **Call shape [`utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L12966):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_toupper(input_c)
  ```

  **C implementation:** [utf8proc.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-405)

  Source: [utf8proc.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-679) · [LMX adapter: db.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12945) · [utf8proc.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-684) · [LMX adapter: db.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12945)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4579a07f100be6cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L9352)

  Returns the utf8proc supported Unicode version as a string MAJOR.MINOR.PATCH.

  **Call shape [`utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L9352):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_unicode_version()
  ```

  **C implementation:** [utf8proc.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-103)

  Source: [utf8proc.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-460) · [LMX adapter: db.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9346) · [utf8proc.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-463) · [LMX adapter: db.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9346)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_175b8d0f76fb30b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L9359)

  Returns the utf8proc API version as a string MAJOR.MINOR.PATCH (http://semver.org format), possibly with a "-dev" suffix for development versions.

  **Call shape [`utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L9359):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_version()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Should follow semantic-versioning rules (semver.org) based on API
  compatibility.  (Note that the shared-library version number will
  be different, being based on ABI compatibility.):

  </details>

  **C implementation:** [utf8proc.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-99)

  Source: [utf8proc.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=en#line-94) · [utf8proc.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=en#line-453) · [LMX adapter: db.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9346)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0b24fe675a5187b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-runtime"></a>
## Initialization and resources

Initialization and cleanup apply to the driver as a whole. Version queries inspect the driver, while optional-value helpers store a value separately from its presence flag.

| Arguments | Meaning and use |
| --- | --- |
| `opt`, `buf`, `num`, `source`, `copy`, `required_major`, `required_minor`, `required_micro` | An optional object and copied value, random-data buffer or version triple to check. usec specifies a microsecond interval. |

- [`db\document\mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L1325)

  mongoc_check_version:

  **Call shape [`mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L1325):**

  ```lm2
  db\document\mongo_c_driver\mongoc_check_version(input_required_major input_required_minor input_required_micro)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  True if libmongoc's version is greater than or equal to the required
  version.

  </details>

  **C implementation:** [mongoc-version-functions.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-74)

  Source: [mongoc-version-functions.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-67) · [mongoc-version-functions.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=en#line-38) · [LMX adapter: db.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1315)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_28011e0e1cccaf35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L9603)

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

  **Call shape [`mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L9603):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cleanup()
  ```

  **C implementation:** [mongoc-init.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.c&lang=en#line-205)

  Source: [mongoc-init.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.h&lang=en#line-32) · [LMX adapter: db.lm2:9599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9599) · [example-client.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_85aafcdd359a0f5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_major_version`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_708b6ea3ca496f2e)

  mongoc_get_major_version:

  **Call form `mongoc_get_major_version`:** the extracted source declaration is unresolved

  <details>
  <summary>Details from the library documentation</summary>

  Helper function to return the runtime major version of the library.

  </details>

  **C implementation:** [mongoc-version-functions.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-28)

  Source: [mongoc-version-functions.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-22) · [mongoc-version-functions.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=en#line-30) · [LMX description: databases_mongo_c_driver.lmx:2121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_708b6ea3ca496f2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L9332)

  mongoc_get_micro_version:

  **Call shape [`mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L9332):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_micro_version()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Helper function to return the runtime micro version of the library.

  </details>

  **C implementation:** [mongoc-version-functions.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-51)

  Source: [mongoc-version-functions.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-45) · [mongoc-version-functions.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=en#line-34) · [LMX adapter: db.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9326)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8f7acbed96bcb13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L9338)

  mongoc_get_minor_version:

  **Call shape [`mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L9338):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_minor_version()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Helper function to return the runtime minor version of the library.

  </details>

  **C implementation:** [mongoc-version-functions.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-40)

  Source: [mongoc-version-functions.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-34) · [mongoc-version-functions.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=en#line-32) · [LMX adapter: db.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9326)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2d2a1fdcf00c9800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L9323)

  mongoc_get_version:

  **Call shape [`mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L9323):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_version()
  ```

  <a id="worked-capi_3413b52c6eb58a36"></a>
  **LMX example · `mongoc_get_version`**

  Save the address returned by `mongoc_get_version` and check it before accessing the data.

  ```lm2
  const: @char: address := db\document\mongo_c_driver\mongoc_get_version()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Helper function to return the runtime string version of the library.

  </details>

  **C implementation:** [mongoc-version-functions.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-62)

  Source: [mongoc-version-functions.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=en#line-56) · [mongoc-version-functions.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=en#line-36) · [LMX adapter: db.lm2:9317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9317)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3413b52c6eb58a36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_init`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5efa5b1f4dc30017)

  **Call form `mongoc_init`:** the extracted source declaration is unresolved

  **Upstream usage excerpt:**

  ```c
  bson_t query;
  char *str;
  const char *uri_string = "mongodb://127.0.0.1/?appname=client-example";
  mongoc_uri_t *uri;

  mongoc_init();
  if (argc > 1) {
     uri_string = argv[1];
  }

  if (argc > 2) {
     collection_name = argv[2];
  }
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **C implementation:** [mongoc-init.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.c&lang=en#line-159)

  Source: [mongoc-init.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.h&lang=en#line-30) · [LMX description: databases_mongo_c_driver.lmx:2176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2176) · [example-client.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5efa5b1f4dc30017).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L1999)

  **Call shape [`mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L1999):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_copy(input_source input_copy)
  ```

  **C implementation:** [mongoc-optional.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=en#line-49)

  Source: [mongoc-optional.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=en#line-46) · [LMX adapter: db.lm2:1993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1993)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7d9424b1dbbccffc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L12509)

  **Call shape [`mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L12509):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_init(input_opt)
  ```

  **C implementation:** [mongoc-optional.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=en#line-20)

  Source: [mongoc-optional.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=en#line-34) · [LMX adapter: db.lm2:12505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12505)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f4481a14ed02bda4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L11106)

  **Call shape [`mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L11106):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_is_set(input_opt)
  ```

  **C implementation:** [mongoc-optional.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=en#line-27)

  Source: [mongoc-optional.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=en#line-37) · [LMX adapter: db.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11100)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c5d664604fe9cb2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L1487)

  **Call shape [`mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L1487):**

  ```lm2
  db\document\mongo_c_driver\mongoc_rand_add(input_buf input_num input_entropy)
  ```

  **C implementation — source variants:** [mongoc-rand-cng.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=en#line-67) · [mongoc-rand-common-crypto.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=en#line-43) · [mongoc-rand-openssl.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=en#line-54)

  Source: [mongoc-rand.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=en#line-33) · [LMX adapter: db.lm2:1479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1479)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b9a0052b6cb0da8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_rand_seed`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc410caa12d965e2)

  **Call form `mongoc_rand_seed`:** the extracted source declaration is unresolved

  **C implementation — source variants:** [mongoc-rand-cng.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=en#line-59) · [mongoc-rand-common-crypto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=en#line-37) · [mongoc-rand-openssl.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=en#line-48)

  Source: [mongoc-rand.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=en#line-31) · [LMX description: databases_mongo_c_driver.lmx:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2252)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc410caa12d965e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L1514)

  **Call shape [`mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L1514):**

  ```lm2
  db\document\mongo_c_driver\mongoc_usleep_default_impl(input_usec input_user_data)
  ```

  **C implementation:** [mongoc-util.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-util.c&lang=en#line-120)

  Source: [mongoc-sleep.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-sleep.h&lang=en#line-35) · [LMX adapter: db.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1508)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_295994f10c1fc334).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md)
