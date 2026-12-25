# Monitoring and diagnostics

Monitoring and diagnostics — the libbson and MongoDB C Driver libraries.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db.document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson and MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-monitoring"></a>
## Monitoring and diagnostics

APM callbacks receive command, connection and server-state events. Accessors inspect an event already delivered; logging options control message levels and output.

### Command events

| Arguments | Meaning and use |
| --- | --- |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `event`, `callbacks`, `cb` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db.document\mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L8793)

  **Call shape [`mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L8793):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_command_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-487)

  Source: [mongoc-apm.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-153) · [LMX adapter: db.lm2:8787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8787)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3c25e7fd3de509e4).

  <a id="reading-method-capi_3c25e7fd3de509e4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L8838)

  **Call shape [`mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L8838):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-553)

  Source: [mongoc-apm.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-184) · [LMX adapter: db.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8832)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_104b0cfdb8e92829).

  <a id="reading-method-capi_104b0cfdb8e92829"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L8799)

  **Call shape [`mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L8799):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_database_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-560)

  Source: [mongoc-apm.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-156) · [LMX adapter: db.lm2:8787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8787)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8731eb450d668384).

  <a id="reading-method-capi_8731eb450d668384"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L8810)

  command-failed event fields

  **Call shape [`mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L8810):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_duration(input_event)
  ```

  <a id="worked-capi_70b9d642ad945b16"></a>
  **LMX example · `mongoc_apm_command_failed_get_duration`**

  Compare the result of `mongoc_apm_command_failed_get_duration` with a reference value `expected` of the same type.

  ```lm2
  observed :int64_t db.document\mongo_c_driver\mongoc_apm_command_failed_get_duration(event)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mongoc-apm.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-480)

  Source: [mongoc-apm.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-477) · [mongoc-apm.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-150) · [LMX adapter: db.lm2:8803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8803)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_70b9d642ad945b16).

  <a id="reading-method-capi_70b9d642ad945b16"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1647)

  **Call shape [`mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1647):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_error(input_event input_error)
  ```

  **C implementation:** [mongoc-apm.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-494)

  Source: [mongoc-apm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-160) · [LMX adapter: db.lm2:1639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1639) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:1639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1639)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2e34e880e249bfc2).

  <a id="reading-method-capi_2e34e880e249bfc2"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L8868)

  **Call shape [`mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L8868):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-520)

  Source: [mongoc-apm.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-172) · [LMX adapter: db.lm2:8862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8862)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0e453a690290f84c).

  <a id="reading-method-capi_0e453a690290f84c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L8816)

  **Call shape [`mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L8816):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_operation_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-513)

  Source: [mongoc-apm.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-169) · [LMX adapter: db.lm2:8803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8803)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4f95b950faa673bf).

  <a id="reading-method-capi_4f95b950faa673bf"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/db.lm2#L8858)

  **Call shape [`mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/db.lm2#L8858):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_reply(input_event)
  ```

  **C implementation:** [mongoc-apm.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-500)

  Source: [mongoc-apm.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-163) · [LMX adapter: db.lm2:8852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8852)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ce6e98aa5947e152).

  <a id="reading-method-capi_ce6e98aa5947e152"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L8822)

  **Call shape [`mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L8822):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_request_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-506)

  Source: [mongoc-apm.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-166) · [LMX adapter: db.lm2:8803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8803)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4fb5c231417fb527).

  <a id="reading-method-capi_4fb5c231417fb527"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L8828)

  **Call shape [`mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L8828):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_server_connection_id_int64(input_event)
  ```

  **C implementation:** [mongoc-apm.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-546)

  Source: [mongoc-apm.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-181) · [LMX adapter: db.lm2:8803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8803)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_99d23ae307761f7c).

  <a id="reading-method-capi_99d23ae307761f7c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L8878)

  **Call shape [`mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L8878):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_server_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-527)

  Source: [mongoc-apm.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-175) · [LMX adapter: db.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8872)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7e69f9c54876d559).

  <a id="reading-method-capi_7e69f9c54876d559"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L8848)

  **Call shape [`mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L8848):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_failed_get_service_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-534)

  Source: [mongoc-apm.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-178) · [LMX adapter: db.lm2:8842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8842)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bcb14e4301dbef5c).

  <a id="reading-method-capi_bcb14e4301dbef5c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/db.lm2#L8948)

  command-started event fields

  **Call shape [`mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/db.lm2#L8948):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_command(input_event)
  ```

  **C implementation:** [mongoc-apm.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-321)

  Source: [mongoc-apm.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-318) · [mongoc-apm.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-81) · [LMX adapter: db.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8941)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab08c750a47076ab).

  <a id="reading-method-capi_ab08c750a47076ab"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L8889)

  **Call shape [`mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L8889):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_command_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-335)

  Source: [mongoc-apm.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-87) · [LMX adapter: db.lm2:8883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8883)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a23a3b945e3b1ac8).

  <a id="reading-method-capi_a23a3b945e3b1ac8"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L8927)

  **Call shape [`mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L8927):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-389)

  Source: [mongoc-apm.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-108) · [LMX adapter: db.lm2:8921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8921)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_479bc2b5f79af752).

  <a id="reading-method-capi_479bc2b5f79af752"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L8895)

  **Call shape [`mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L8895):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_database_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-328)

  Source: [mongoc-apm.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-84) · [LMX adapter: db.lm2:8883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8883)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8ff11d8c0cda93d).

  <a id="reading-method-capi_d8ff11d8c0cda93d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L8958)

  **Call shape [`mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L8958):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-356)

  Source: [mongoc-apm.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-96) · [LMX adapter: db.lm2:8952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8952)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a1394a5e29b4df64).

  <a id="reading-method-capi_a1394a5e29b4df64"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L8905)

  **Call shape [`mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L8905):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_operation_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-349)

  Source: [mongoc-apm.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-93) · [LMX adapter: db.lm2:8899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8899)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54944aad14b09c2d).

  <a id="reading-method-capi_54944aad14b09c2d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L8911)

  **Call shape [`mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L8911):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_request_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-342)

  Source: [mongoc-apm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-90) · [LMX adapter: db.lm2:8899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8899)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5eef23bfe08495e).

  <a id="reading-method-capi_f5eef23bfe08495e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L8917)

  **Call shape [`mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L8917):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_server_connection_id_int64(input_event)
  ```

  **C implementation:** [mongoc-apm.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-382)

  Source: [mongoc-apm.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-105) · [LMX adapter: db.lm2:8899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8899)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_418196d6c8b8f834).

  <a id="reading-method-capi_418196d6c8b8f834"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L8968)

  **Call shape [`mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L8968):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_server_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-363)

  Source: [mongoc-apm.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-99) · [LMX adapter: db.lm2:8962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8962)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d08a07eaaaf7f2fe).

  <a id="reading-method-capi_d08a07eaaaf7f2fe"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L8937)

  **Call shape [`mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L8937):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_started_get_service_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-370)

  Source: [mongoc-apm.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-102) · [LMX adapter: db.lm2:8931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8931)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec20511642a825d0).

  <a id="reading-method-capi_ec20511642a825d0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L8979)

  **Call shape [`mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L8979):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_command_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-412)

  Source: [mongoc-apm.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-120) · [LMX adapter: db.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8973)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cbd106329929357e).

  <a id="reading-method-capi_cbd106329929357e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L9024)

  **Call shape [`mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L9024):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-471)

  Source: [mongoc-apm.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-144) · [LMX adapter: db.lm2:9018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9018)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_628354e021753bdd).

  <a id="reading-method-capi_628354e021753bdd"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L8985)

  **Call shape [`mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L8985):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_database_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-418)

  Source: [mongoc-apm.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-123) · [LMX adapter: db.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8973)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_077043f0e37eede6).

  <a id="reading-method-capi_077043f0e37eede6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L8996)

  command-succeeded event fields

  **Call shape [`mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L8996):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_duration(input_event)
  ```

  **C implementation:** [mongoc-apm.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-398)

  Source: [mongoc-apm.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-395) · [mongoc-apm.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-114) · [LMX adapter: db.lm2:8989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8989)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_53181e5f2f962e98).

  <a id="reading-method-capi_53181e5f2f962e98"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L9054)

  **Call shape [`mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L9054):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-438)

  Source: [mongoc-apm.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-132) · [LMX adapter: db.lm2:9048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9048)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b4f6509c7d99d288).

  <a id="reading-method-capi_b4f6509c7d99d288"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L9002)

  **Call shape [`mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L9002):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_operation_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-431)

  Source: [mongoc-apm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-129) · [LMX adapter: db.lm2:8989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8989)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c844704fcbdec5cb).

  <a id="reading-method-capi_c844704fcbdec5cb"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L9044)

  **Call shape [`mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L9044):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_reply(input_event)
  ```

  **C implementation:** [mongoc-apm.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-405)

  Source: [mongoc-apm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-117) · [LMX adapter: db.lm2:9038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9038)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f2ec201afc3df51d).

  <a id="reading-method-capi_f2ec201afc3df51d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L9008)

  **Call shape [`mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L9008):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_request_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-424)

  Source: [mongoc-apm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-126) · [LMX adapter: db.lm2:8989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8989)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f35c718de006b421).

  <a id="reading-method-capi_f35c718de006b421"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L9014)

  **Call shape [`mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L9014):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_server_connection_id_int64(input_event)
  ```

  **C implementation:** [mongoc-apm.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-464)

  Source: [mongoc-apm.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-141) · [LMX adapter: db.lm2:8989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8989)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_18ad5230b87c0b10).

  <a id="reading-method-capi_18ad5230b87c0b10"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9064)

  **Call shape [`mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9064):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_server_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-445)

  Source: [mongoc-apm.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-135) · [LMX adapter: db.lm2:9058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9058)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec33d3a25c0d1669).

  <a id="reading-method-capi_ec33d3a25c0d1669"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L9034)

  **Call shape [`mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L9034):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_command_succeeded_get_service_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-452)

  Source: [mongoc-apm.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-138) · [LMX adapter: db.lm2:9028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9028)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_26a45794fada58d5).

  <a id="reading-method-capi_26a45794fada58d5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L2870)

  **Call shape [`mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L2870):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_command_failed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-839)

  Source: [mongoc-apm.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-346) · [LMX adapter: db.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2864)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d506ccaea5a16c10).

  <a id="reading-method-capi_d506ccaea5a16c10"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/db.lm2#L2881)

  **Call shape [`mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/db.lm2#L2881):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_command_started_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-825)

  Source: [mongoc-apm.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-340) · [LMX adapter: db.lm2:2875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2875)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75a340d83ae92a78).

  <a id="reading-method-capi_75a340d83ae92a78"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L2892)

  **Call shape [`mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L2892):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_command_succeeded_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-832)

  Source: [mongoc-apm.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-343) · [LMX adapter: db.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2886)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_011eb3122d341450).

  <a id="reading-method-capi_011eb3122d341450"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Server and topology events

| Arguments | Meaning and use |
| --- | --- |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `event`, `callbacks`, `cb`, `topology_id`, `td`, `description` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db.document\mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9075)

  **Call shape [`mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9075):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_changed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-597)

  Source: [mongoc-apm.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-202) · [LMX adapter: db.lm2:9069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9069)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9addff9c624e0434).

  <a id="reading-method-capi_9addff9c624e0434"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/db.lm2#L9086)

  server-changed event fields

  **Call shape [`mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/db.lm2#L9086):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_changed_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-569)

  Source: [mongoc-apm.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-566) · [mongoc-apm.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-190) · [LMX adapter: db.lm2:9079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9079)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_645f0c752e0221a2).

  <a id="reading-method-capi_645f0c752e0221a2"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L9096)

  **Call shape [`mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L9096):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_changed_get_new_description(input_event)
  ```

  **C implementation:** [mongoc-apm.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-590)

  Source: [mongoc-apm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-199) · [LMX adapter: db.lm2:9090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9090)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6b6e61b4dcae919f).

  <a id="reading-method-capi_6b6e61b4dcae919f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L9102)

  **Call shape [`mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L9102):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_changed_get_previous_description(input_event)
  ```

  **C implementation:** [mongoc-apm.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-583)

  Source: [mongoc-apm.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-196) · [LMX adapter: db.lm2:9090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9090)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c69f64ed4bd26089).

  <a id="reading-method-capi_c69f64ed4bd26089"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1659)

  **Call shape [`mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1659):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_changed_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-576)

  Source: [mongoc-apm.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-193) · [LMX adapter: db.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1652)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3c735dbe8d11fe1).

  <a id="reading-method-capi_d3c735dbe8d11fe1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9112)

  **Call shape [`mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9112):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_closed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-643)

  Source: [mongoc-apm.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-226) · [LMX adapter: db.lm2:9107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9107)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7c01c707a06727ad).

  <a id="reading-method-capi_7c01c707a06727ad"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/db.lm2#L9122)

  server-closed event fields

  **Call shape [`mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/db.lm2#L9122):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_closed_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-629)

  Source: [mongoc-apm.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-626) · [mongoc-apm.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-220) · [LMX adapter: db.lm2:9116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9116)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_83e363de0b0a4cb7).

  <a id="reading-method-capi_83e363de0b0a4cb7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1670)

  **Call shape [`mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1670):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_closed_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-636)

  Source: [mongoc-apm.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-223) · [LMX adapter: db.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1664)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cb2815feed0e162e).

  <a id="reading-method-capi_cb2815feed0e162e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L9144)

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L9144):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_awaited(input_event)
  ```

  **C implementation:** [mongoc-apm.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-799)

  Source: [mongoc-apm.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-307) · [LMX adapter: db.lm2:9138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc46525587d23358).

  <a id="reading-method-capi_cc46525587d23358"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9154)

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9154):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-793)

  Source: [mongoc-apm.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-304) · [LMX adapter: db.lm2:9148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9148)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8b35acf7d7471b08).

  <a id="reading-method-capi_8b35acf7d7471b08"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L9134)

  heartbeat-failed event fields

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L9134):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_duration(input_event)
  ```

  **C implementation:** [mongoc-apm.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-772)

  Source: [mongoc-apm.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-769) · [mongoc-apm.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-295) · [LMX adapter: db.lm2:9127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9127)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_904c5bab6e2a47f9).

  <a id="reading-method-capi_904c5bab6e2a47f9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1683)

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1683):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_error(input_event input_error)
  ```

  **C implementation:** [mongoc-apm.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-779)

  Source: [mongoc-apm.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-298) · [LMX adapter: db.lm2:1675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1675) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:1675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1675)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfb957185656c8cc).

  <a id="reading-method-capi_cfb957185656c8cc"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L9164)

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L9164):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-786)

  Source: [mongoc-apm.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-301) · [LMX adapter: db.lm2:9158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9158)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c1f8ee6526dd23c9).

  <a id="reading-method-capi_c1f8ee6526dd23c9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L9175)

  **Call shape [`mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L9175):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_awaited(input_event)
  ```

  **C implementation:** [mongoc-apm.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-727)

  Source: [mongoc-apm.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-271) · [LMX adapter: db.lm2:9169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9169)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec4c767fec238a32).

  <a id="reading-method-capi_ec4c767fec238a32"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L9185)

  **Call shape [`mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L9185):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-721)

  Source: [mongoc-apm.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-268) · [LMX adapter: db.lm2:9179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9179)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7f4ba98f65c7357c).

  <a id="reading-method-capi_7f4ba98f65c7357c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L9196)

  heartbeat-started event field

  **Call shape [`mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L9196):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-714)

  Source: [mongoc-apm.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-711) · [mongoc-apm.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-265) · [LMX adapter: db.lm2:9189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9189)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a4b38cf0193d7633).

  <a id="reading-method-capi_a4b38cf0193d7633"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L9218)

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L9218):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_awaited(input_event)
  ```

  **C implementation:** [mongoc-apm.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-763)

  Source: [mongoc-apm.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-289) · [LMX adapter: db.lm2:9212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9212)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f1df8ad575f471c3).

  <a id="reading-method-capi_f1df8ad575f471c3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L9228)

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L9228):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-757)

  Source: [mongoc-apm.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-286) · [LMX adapter: db.lm2:9222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9222)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4582671ae5e58571).

  <a id="reading-method-capi_4582671ae5e58571"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L9208)

  heartbeat-succeeded event fields

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L9208):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_duration(input_event)
  ```

  **C implementation:** [mongoc-apm.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-736)

  Source: [mongoc-apm.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-733) · [mongoc-apm.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-277) · [LMX adapter: db.lm2:9201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9201)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6c92aed4bb081b3).

  <a id="reading-method-capi_f6c92aed4bb081b3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L9248)

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L9248):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-750)

  Source: [mongoc-apm.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-283) · [LMX adapter: db.lm2:9242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9242)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8018729f687f3023).

  <a id="reading-method-capi_8018729f687f3023"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L9238)

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L9238):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_reply(input_event)
  ```

  **C implementation:** [mongoc-apm.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-743)

  Source: [mongoc-apm.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-280) · [LMX adapter: db.lm2:9232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9232)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6371fc992ffdfba).

  <a id="reading-method-capi_a6371fc992ffdfba"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L9259)

  **Call shape [`mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L9259):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_opening_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-620)

  Source: [mongoc-apm.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-214) · [LMX adapter: db.lm2:9253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9253)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c603487cf04d0aca).

  <a id="reading-method-capi_c603487cf04d0aca"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/db.lm2#L9270)

  server-opening event fields

  **Call shape [`mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/db.lm2#L9270):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_opening_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-606)

  Source: [mongoc-apm.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-603) · [mongoc-apm.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-208) · [LMX adapter: db.lm2:9263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9263)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d34b786d42d5ae64).

  <a id="reading-method-capi_d34b786d42d5ae64"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1695)

  **Call shape [`mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1695):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_server_opening_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-613)

  Source: [mongoc-apm.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-211) · [LMX adapter: db.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1688)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6d345b45a5510e8).

  <a id="reading-method-capi_a6d345b45a5510e8"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L2903)

  **Call shape [`mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L2903):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_server_changed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-845)

  Source: [mongoc-apm.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-349) · [LMX adapter: db.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2897)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec36803b72bcc82d).

  <a id="reading-method-capi_ec36803b72bcc82d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L2914)

  **Call shape [`mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L2914):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_server_closed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-859)

  Source: [mongoc-apm.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-355) · [LMX adapter: db.lm2:2908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2908)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5ba7290b7ff72c9).

  <a id="reading-method-capi_d5ba7290b7ff72c9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L2925)

  **Call shape [`mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L2925):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_server_heartbeat_failed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-903)

  Source: [mongoc-apm.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-375) · [LMX adapter: db.lm2:2919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2919)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_21f0dc89209f8bea).

  <a id="reading-method-capi_21f0dc89209f8bea"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/db.lm2#L2936)

  **Call shape [`mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/db.lm2#L2936):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_server_heartbeat_started_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-887)

  Source: [mongoc-apm.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-367) · [LMX adapter: db.lm2:2930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2930)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c358aa735521cdfa).

  <a id="reading-method-capi_c358aa735521cdfa"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L2947)

  **Call shape [`mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L2947):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_server_heartbeat_succeeded_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-895)

  Source: [mongoc-apm.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-371) · [LMX adapter: db.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2941)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3359ff9d6c7f14ca).

  <a id="reading-method-capi_3359ff9d6c7f14ca"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L2958)

  **Call shape [`mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L2958):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_server_opening_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-852)

  Source: [mongoc-apm.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-352) · [LMX adapter: db.lm2:2952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2952)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d34f4c0bd35acd42).

  <a id="reading-method-capi_d34f4c0bd35acd42"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L2969)

  **Call shape [`mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L2969):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_topology_changed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-866)

  Source: [mongoc-apm.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-358) · [LMX adapter: db.lm2:2963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2963)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfcb1559df73057e).

  <a id="reading-method-capi_cfcb1559df73057e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L2980)

  **Call shape [`mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L2980):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_topology_closed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-880)

  Source: [mongoc-apm.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-364) · [LMX adapter: db.lm2:2974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2974)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2f139a042f6245ea).

  <a id="reading-method-capi_2f139a042f6245ea"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L2991)

  **Call shape [`mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L2991):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_set_topology_opening_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-873)

  Source: [mongoc-apm.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-361) · [LMX adapter: db.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2985)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6062ed31ab24ebb).

  <a id="reading-method-capi_d6062ed31ab24ebb"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9281)

  **Call shape [`mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9281):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_topology_changed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-673)

  Source: [mongoc-apm.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-241) · [LMX adapter: db.lm2:9275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9275)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fa4fa419b580e325).

  <a id="reading-method-capi_fa4fa419b580e325"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L9291)

  **Call shape [`mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L9291):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_topology_changed_get_new_description(input_event)
  ```

  **C implementation:** [mongoc-apm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-666)

  Source: [mongoc-apm.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-238) · [LMX adapter: db.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9285)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7f719445bc858ec4).

  <a id="reading-method-capi_7f719445bc858ec4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L9297)

  **Call shape [`mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L9297):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_topology_changed_get_previous_description(input_event)
  ```

  **C implementation:** [mongoc-apm.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-659)

  Source: [mongoc-apm.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-235) · [LMX adapter: db.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9285)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_520834008e11be2e).

  <a id="reading-method-capi_520834008e11be2e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1708)

  topology-changed event fields

  **Call shape [`mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1708):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_topology_changed_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-652)

  Source: [mongoc-apm.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-649) · [mongoc-apm.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-232) · [LMX adapter: db.lm2:1700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1700)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5df079f13f0bfc38).

  <a id="reading-method-capi_5df079f13f0bfc38"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9308)

  **Call shape [`mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L9308):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_topology_closed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-705)

  Source: [mongoc-apm.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-259) · [LMX adapter: db.lm2:9302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9302)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fa583c69ac6875e2).

  <a id="reading-method-capi_fa583c69ac6875e2"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1721)

  topology-closed event field

  **Call shape [`mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1721):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_topology_closed_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-698)

  Source: [mongoc-apm.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-695) · [mongoc-apm.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-256) · [LMX adapter: db.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1713)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_683e9b8fc2be4fb9).

  <a id="reading-method-capi_683e9b8fc2be4fb9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L9319)

  **Call shape [`mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L9319):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_topology_opening_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-689)

  Source: [mongoc-apm.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-250) · [LMX adapter: db.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9313)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3bc219417e47e33).

  <a id="reading-method-capi_d3bc219417e47e33"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1734)

  topology-opening event field

  **Call shape [`mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1734):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_topology_opening_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-682)

  Source: [mongoc-apm.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-679) · [mongoc-apm.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-247) · [LMX adapter: db.lm2:1726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1726)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4a761ec6f907b71).

  <a id="reading-method-capi_e4a761ec6f907b71"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L7062)

  **Call shape [`mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L7062):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_deprecation_errors(input_api input_deprecation_errors)
  ```

  **C implementation:** [mongoc-server-api.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-92)

  Source: [mongoc-server-api.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-52) · [LMX adapter: db.lm2:7056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7056)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45aac773c2a98428).

  <a id="reading-method-capi_45aac773c2a98428"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L9975)

  **Call shape [`mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L9975):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_get_deprecation_errors(input_api)
  ```

  **C implementation:** [mongoc-server-api.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-99)

  Source: [mongoc-server-api.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-55) · [LMX adapter: db.lm2:9970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9970)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9ec535bed12be008).

  <a id="reading-method-capi_9ec535bed12be008"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L11503)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L11503):**

  ```lm2
  db.document\mongo_c_driver\mongoc_topology_description_destroy(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_topology_description_destroy --

  Destroy allocated resources within @description and free
  .

  </details>

  **C implementation:** [mongoc-topology-description.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-256)

  Source: [mongoc-topology-description.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-239) · [mongoc-topology-description.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-34) · [LMX adapter: db.lm2:11497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11497)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44f0f1f1991e0ceb).

  <a id="reading-method-capi_44f0f1f1991e0ceb"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/db.lm2#L1972)

  **Call shape [`mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/db.lm2#L1972):**

  ```lm2
  db.document\mongo_c_driver\mongoc_topology_description_get_servers(input_td input_n)
  ```

  **C implementation:** [mongoc-topology-description.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2660)

  Source: [mongoc-topology-description.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-50) · [LMX adapter: db.lm2:1965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1965)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_13c1201846a3ef0f).

  <a id="reading-method-capi_13c1201846a3ef0f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/db.lm2#L1960)

  --------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/db.lm2#L1960):**

  ```lm2
  db.document\mongo_c_driver\mongoc_topology_description_has_readable_server(input_td input_prefs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_topology_description_has_readable_server --

  SDAM Monitoring Spec:
  "Determines if the topology has a readable server available."

  NOTE: this method should only be called by user code in an SDAM
  Monitoring callback.

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [mongoc-topology-description.c:2567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2567)

  Source: [mongoc-topology-description.c:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2553) · [mongoc-topology-description.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-40) · [LMX adapter: db.lm2:1951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1951)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4409cbe3aaf80f9).

  <a id="reading-method-capi_e4409cbe3aaf80f9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/db.lm2#L10203)

  --------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/db.lm2#L10203):**

  ```lm2
  db.document\mongo_c_driver\mongoc_topology_description_has_writable_server(input_td)
  ```

  <a id="worked-capi_f64970a89ff9f956"></a>
  **LMX example · `mongoc_topology_description_has_writable_server`**

  Record the answer from `mongoc_topology_description_has_writable_server` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_topology_description_has_writable_server(td)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_topology_description_has_writable_server --

  SDAM Monitoring Spec:
  "Determines if the topology has a writable server available."

  NOTE: this method should only be called by user code in an SDAM
  Monitoring callback.

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [mongoc-topology-description.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2594)

  Source: [mongoc-topology-description.c:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2580) · [mongoc-topology-description.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-44) · [LMX adapter: db.lm2:10197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10197)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f64970a89ff9f956).

  <a id="reading-method-capi_f64970a89ff9f956"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L10182)

  -------------------------------------------------------------------------

  **Result:** A copy of a topology description that you must destroy with
  mongoc_topology_description_destroy, or NULL if @description is NULL.

  Side effects:
  None.

  -------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L10182):**

  ```lm2
  db.document\mongo_c_driver\mongoc_topology_description_new_copy(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_topology_description_new_copy --

  Allocates a new topology description and deep-copies @description to it
  using _mongoc_topology_description_copy_to.

  </details>

  **C implementation:** [mongoc-topology-description.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-189)

  Source: [mongoc-topology-description.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-171) · [mongoc-topology-description.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-37) · [LMX adapter: db.lm2:10173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10173)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d9f5da588ceb4202).

  <a id="reading-method-capi_d9f5da588ceb4202"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_topology_description_type`](../../docs/core_catalog/bindings/db.lm2#L10193)

  --------------------------------------------------------------------------

  **Result:** A string.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_type`](../../docs/core_catalog/bindings/db.lm2#L10193):**

  ```lm2
  db.document\mongo_c_driver\mongoc_topology_description_type(input_td)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_topology_description_type --

  Get this topology's type, one of the types defined in the Server
  Discovery And Monitoring Spec.

  NOTE: this method should only be called by user code in an SDAM
  Monitoring callback.

  </details>

  **C implementation:** [mongoc-topology-description.c:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2622)

  Source: [mongoc-topology-description.c:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2605) · [mongoc-topology-description.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-47) · [LMX adapter: db.lm2:10186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10186)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11de3238f4b33ac9).

  <a id="reading-method-capi_11de3238f4b33ac9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L10287)

  **Call shape [`mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L10287):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_server_monitoring_mode(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2928)

  Source: [mongoc-uri.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-243) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9c544cb3bfb8288f).

  <a id="reading-method-capi_9c544cb3bfb8288f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L7626)

  **Call shape [`mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L7626):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_server_monitoring_mode(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2937)

  Source: [mongoc-uri.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-246) · [LMX adapter: db.lm2:7590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7590) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7a8e12f17471534a).

  <a id="reading-method-capi_7a8e12f17471534a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Logging

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `out` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `entry`, `user_data`, `log_func` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |
| `opts`, `log_level`, `level`, `component`, `log_domain`, `name`, `out`, `message` | Logging component and level, message and document-length limit. Format supplies the template for a formatted message. |

- [`db.document\mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L4673)

  **Call shape [`mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L4673):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_set_structured_log_opts(input_pool input_opts)
  ```

  **C implementation:** [mongoc-client-pool.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-600)

  Source: [mongoc-client-pool.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-85) · [LMX adapter: db.lm2:4665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4665)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9266e7bd02211d6).

  <a id="reading-method-capi_f9266e7bd02211d6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L5264)

  **Call shape [`mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L5264):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_structured_log_opts(input_client input_opts)
  ```

  **C implementation:** [mongoc-client.c:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2396)

  Source: [mongoc-client.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-238) · [LMX adapter: db.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5255) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5255)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_183d734058115063).

  <a id="reading-method-capi_183d734058115063"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_log`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8978f1b99abc518f)

  **Call form `mongoc_log`:** variadic arguments require a finite typed specialization

  **C implementation:** [mongoc-log.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-99)

  Source: [mongoc-log.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-95) · [LMX description: databases_mongo_c_driver.lmx:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2179)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8978f1b99abc518f).

  <a id="reading-method-capi_8978f1b99abc518f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_log_default_handler`](../../docs/core_catalog/bindings/db.lm2#L1490)

  **Call shape [`mongoc_log_default_handler`](../../docs/core_catalog/bindings/db.lm2#L1490):**

  ```lm2
  db.document\mongo_c_driver\mongoc_log_default_handler(input_log_level input_log_domain input_message input_user_data)
  ```

  **C implementation:** [mongoc-log.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-152)

  Source: [mongoc-log.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-99) · [LMX adapter: db.lm2:1481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1481)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1edafb8330d16ba1).

  <a id="reading-method-capi_1edafb8330d16ba1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_log_level_str`](../../docs/core_catalog/bindings/db.lm2#L7993)

  **Call shape [`mongoc_log_level_str`](../../docs/core_catalog/bindings/db.lm2#L7993):**

  ```lm2
  db.document\mongo_c_driver\mongoc_log_level_str(input_log_level)
  ```

  **C implementation:** [mongoc-log.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-128)

  Source: [mongoc-log.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-109) · [LMX adapter: db.lm2:7988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7988) · [mongoc-log.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-104) · [LMX adapter: db.lm2:7988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7988)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c55f9af925ed001).

  <a id="reading-method-capi_8c55f9af925ed001"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_log_set_handler`](../../docs/core_catalog/bindings/db.lm2#L1476)

  **Call shape [`mongoc_log_set_handler`](../../docs/core_catalog/bindings/db.lm2#L1476):**

  ```lm2
  db.document\mongo_c_driver\mongoc_log_set_handler(input_log_func input_user_data)
  ```

  **C implementation:** [mongoc-log.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-58)

  Source: [mongoc-log.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-78) · [LMX adapter: db.lm2:1470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1470) · [mongoc-log.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-72) · [LMX adapter: db.lm2:1470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1470)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d17eb64b3e65bed).

  <a id="reading-method-capi_0d17eb64b3e65bed"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_log_trace_disable`](../../docs/core_catalog/bindings/db.lm2#L8370)

  **Call shape [`mongoc_log_trace_disable`](../../docs/core_catalog/bindings/db.lm2#L8370):**

  ```lm2
  db.document\mongo_c_driver\mongoc_log_trace_disable()
  ```

  **C implementation:** [mongoc-log.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-84)

  Source: [mongoc-log.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-127) · [LMX adapter: db.lm2:8361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8361)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_22773c1dde78849c).

  <a id="reading-method-capi_22773c1dde78849c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_log_trace_enable`](../../docs/core_catalog/bindings/db.lm2#L8375)

  **Call shape [`mongoc_log_trace_enable`](../../docs/core_catalog/bindings/db.lm2#L8375):**

  ```lm2
  db.document\mongo_c_driver\mongoc_log_trace_enable()
  ```

  **C implementation:** [mongoc-log.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-75)

  Source: [mongoc-log.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-118) · [LMX adapter: db.lm2:8361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8361)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f4e6b89e79cd534f).

  <a id="reading-method-capi_f4e6b89e79cd534f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/db.lm2#L10137)

  **Call shape [`mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/db.lm2#L10137):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_entry_get_component(input_entry)
  ```

  **C implementation:** [mongoc-structured-log.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-96)

  Source: [mongoc-structured-log.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-96) · [LMX adapter: db.lm2:10131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10131)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fcebe026dd85328e).

  <a id="reading-method-capi_fcebe026dd85328e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/db.lm2#L10147)

  **Call shape [`mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/db.lm2#L10147):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_entry_get_level(input_entry)
  ```

  **C implementation:** [mongoc-structured-log.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-89)

  Source: [mongoc-structured-log.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-93) · [LMX adapter: db.lm2:10141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10141)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a9352d567c99cddf).

  <a id="reading-method-capi_a9352d567c99cddf"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/db.lm2#L10127)

  **Call shape [`mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/db.lm2#L10127):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_entry_get_message_string(input_entry)
  ```

  **C implementation:** [mongoc-structured-log.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-103)

  Source: [mongoc-structured-log.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-99) · [LMX adapter: db.lm2:10121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_071e624de1590e8a).

  <a id="reading-method-capi_071e624de1590e8a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/db.lm2#L10157)

  **Call shape [`mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/db.lm2#L10157):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_entry_message_as_bson(input_entry)
  ```

  **C implementation:** [mongoc-structured-log.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-75)

  Source: [mongoc-structured-log.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-90) · [LMX adapter: db.lm2:10151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10151)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_80d0b5252282a2a2).

  <a id="reading-method-capi_80d0b5252282a2a2"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`db.document\mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/db.lm2#L8043)

  **Call shape [`mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/db.lm2#L8043):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_get_component_name(input_component)
  ```

  **C implementation:** [mongoc-structured-log.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-256)

  Source: [mongoc-structured-log.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-108) · [LMX adapter: db.lm2:8037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8037)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_169bdc8c27bf40f1).

  <a id="reading-method-capi_169bdc8c27bf40f1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/db.lm2#L8053)

  **Call shape [`mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/db.lm2#L8053):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_get_level_name(input_level)
  ```

  **C implementation:** [mongoc-structured-log.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-217)

  Source: [mongoc-structured-log.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-102) · [LMX adapter: db.lm2:8048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8048)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_793f9677499b851d).

  <a id="reading-method-capi_793f9677499b851d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/db.lm2#L1376)

  **Call shape [`mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/db.lm2#L1376):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_get_named_component(input_name input_out)
  ```

  **C implementation:** [mongoc-structured-log.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-264)

  Source: [mongoc-structured-log.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-111) · [LMX adapter: db.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1369)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_112cb30210d42471).

  <a id="reading-method-capi_112cb30210d42471"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/db.lm2#L1388)

  **Call shape [`mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/db.lm2#L1388):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_get_named_level(input_name input_out)
  ```

  **C implementation:** [mongoc-structured-log.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-225)

  Source: [mongoc-structured-log.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-105) · [LMX adapter: db.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1381)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b0c09d5fd8b972a7).

  <a id="reading-method-capi_b0c09d5fd8b972a7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11492)

  **Call shape [`mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11492):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-structured-log.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-471)

  Source: [mongoc-structured-log.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-57) · [LMX adapter: db.lm2:11488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11488)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6ba2ba9d3821b267).

  <a id="reading-method-capi_6ba2ba9d3821b267"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L10168)

  **Call shape [`mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L10168):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_get_max_document_length(input_opts)
  ```

  <a id="worked-capi_73d620024c460422"></a>
  **LMX example · `mongoc_structured_log_opts_get_max_document_length`**

  Compare the result of `mongoc_structured_log_opts_get_max_document_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t db.document\mongo_c_driver\mongoc_structured_log_opts_get_max_document_length(opts)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [mongoc-structured-log.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-280)

  Source: [mongoc-structured-log.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-81) · [LMX adapter: db.lm2:10162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10162)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_73d620024c460422).

  <a id="reading-method-capi_73d620024c460422"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L1946)

  **Call shape [`mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L1946):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_get_max_level_for_component(input_opts input_component)
  ```

  **C implementation:** [mongoc-structured-log.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-112)

  Source: [mongoc-structured-log.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-77) · [LMX adapter: db.lm2:1937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1937)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a22fd2430894424b).

  <a id="reading-method-capi_a22fd2430894424b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8340)

  **Call shape [`mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8340):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_new()
  ```

  **C implementation:** [mongoc-structured-log.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-450)

  Source: [mongoc-structured-log.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-54) · [LMX adapter: db.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8335)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8c3dbab88e47bbe).

  <a id="reading-method-capi_f8c3dbab88e47bbe"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/db.lm2#L7477)

  **Call shape [`mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/db.lm2#L7477):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_set_handler(input_opts input_log_func input_user_data)
  ```

  **C implementation:** [mongoc-structured-log.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-126)

  Source: [mongoc-structured-log.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-60) · [LMX adapter: db.lm2:7469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7469)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dd0a4cd2971a4310).

  <a id="reading-method-capi_dd0a4cd2971a4310"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L7501)

  **Call shape [`mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L7501):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_set_max_document_length(input_opts input_max_document_length)
  ```

  **C implementation:** [mongoc-structured-log.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-286)

  Source: [mongoc-structured-log.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-87) · [LMX adapter: db.lm2:7494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7494)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eb17656c9044963b).

  <a id="reading-method-capi_eb17656c9044963b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/db.lm2#L11479)

  **Call shape [`mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/db.lm2#L11479):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_set_max_document_length_from_env(input_opts)
  ```

  **C implementation:** [mongoc-structured-log.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-297)

  Source: [mongoc-structured-log.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-84) · [LMX adapter: db.lm2:11474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11474)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6eb0d7e3d1b8a91e).

  <a id="reading-method-capi_6eb0d7e3d1b8a91e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/db.lm2#L7489)

  **Call shape [`mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/db.lm2#L7489):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_set_max_level_for_all_components(input_opts input_level)
  ```

  **C implementation:** [mongoc-structured-log.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-162)

  Source: [mongoc-structured-log.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-70) · [LMX adapter: db.lm2:7482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7482)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ffd28d9d9219c33).

  <a id="reading-method-capi_8ffd28d9d9219c33"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L7464)

  **Call shape [`mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L7464):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_set_max_level_for_component(input_opts input_component input_level)
  ```

  **C implementation:** [mongoc-structured-log.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-146)

  Source: [mongoc-structured-log.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-65) · [LMX adapter: db.lm2:7454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ce65948630b9636b).

  <a id="reading-method-capi_ce65948630b9636b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/db.lm2#L11484)

  **Call shape [`mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/db.lm2#L11484):**

  ```lm2
  db.document\mongo_c_driver\mongoc_structured_log_opts_set_max_levels_from_env(input_opts)
  ```

  **C implementation:** [mongoc-structured-log.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-337)

  Source: [mongoc-structured-log.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-74) · [LMX adapter: db.lm2:11474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11474)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6bbdb8409c8c428b).

  <a id="reading-method-capi_6bbdb8409c8c428b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Callback registration and event descriptions

| Arguments | Meaning and use |
| --- | --- |
| `self`, `client`, `pool`, `cursor`, `file`, `stream`, `session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `self`, `callbacks`, `context` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db.document\mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/db.lm2#L10656)

  **Call shape [`mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/db.lm2#L10656):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_callbacks_destroy(input_callbacks)
  ```

  **C implementation:** [mongoc-apm.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-818)

  Source: [mongoc-apm.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-337) · [LMX adapter: db.lm2:10652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10652) · [mongoc-apm.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-818)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3063d78c813325e).

  <a id="reading-method-capi_d3063d78c813325e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/db.lm2#L8156)

  registering callbacks

  **Call shape [`mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/db.lm2#L8156):**

  ```lm2
  db.document\mongo_c_driver\mongoc_apm_callbacks_new()
  ```

  **C implementation:** [mongoc-apm.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-809)

  Source: [mongoc-apm.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-804) · [mongoc-apm.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-334) · [LMX adapter: db.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8150)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6906fcce22f8ed7).

  <a id="reading-method-capi_e6906fcce22f8ed7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/db.lm2#L1749)

  Returns true if there was a top-level error.

  **Call shape [`mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/db.lm2#L1749):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteexception_error(input_self input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1055)

  Source: [mongoc-bulkwrite.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1053) · [mongoc-bulkwrite.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-102) · [LMX adapter: db.lm2:1739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1739)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d123cac60f123bd).

  <a id="reading-method-capi_3d123cac60f123bd"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/db.lm2#L9397)

  **Call shape [`mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/db.lm2#L9397):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteexception_errorreply(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1082)

  Source: [mongoc-bulkwrite.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-123) · [LMX adapter: db.lm2:9391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9391)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45dd3cc26dd97dde).

  <a id="reading-method-capi_45dd3cc26dd97dde"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/db.lm2#L9403)

  **Call shape [`mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/db.lm2#L9403):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteexception_writeconcernerrors(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1075)

  Source: [mongoc-bulkwrite.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-120) · [LMX adapter: db.lm2:9391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9391)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cd2b398345fe6443).

  <a id="reading-method-capi_cd2b398345fe6443"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/db.lm2#L9409)

  **Call shape [`mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/db.lm2#L9409):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteexception_writeerrors(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1068)

  Source: [mongoc-bulkwrite.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-111) · [LMX adapter: db.lm2:9391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9391)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_40b93cc63b24a2f9).

  <a id="reading-method-capi_40b93cc63b24a2f9"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/db.lm2#L1766)

  **Call shape [`mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/db.lm2#L1766):**

  ```lm2
  db.document\mongo_c_driver\mongoc_change_stream_error_document(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [mongoc-change-stream.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-593)

  Source: [mongoc-change-stream.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=en#line-40) · [LMX adapter: db.lm2:1754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1754) · [mongoc-change-stream.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-593)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5cadda12788d775d).

  <a id="reading-method-capi_5cadda12788d775d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/db.lm2#L2083)

  **Call shape [`mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/db.lm2#L2083):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_new_from_uri_with_error(input_uri input_error)
  ```

  **C implementation:** [mongoc-client.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1069)

  Source: [mongoc-client.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-112) · [LMX adapter: db.lm2:2074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2074) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:2074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2074)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81855399b14df7b7).

  <a id="reading-method-capi_81855399b14df7b7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L2070)

  **Call shape [`mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L2070):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_new_with_error(input_uri input_error)
  ```

  **C implementation:** [mongoc-client-pool.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-149)

  Source: [mongoc-client-pool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-45) · [LMX adapter: db.lm2:2061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2061) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:2061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2061)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0cddf4d5eb02404f).

  <a id="reading-method-capi_0cddf4d5eb02404f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L4687)

  **Call shape [`mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L4687):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_set_apm_callbacks(input_pool input_callbacks input_context)
  ```

  **C implementation:** [mongoc-client-pool.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-572)

  Source: [mongoc-client-pool.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-68) · [LMX adapter: db.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4678)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15b36b869c7be405).

  <a id="reading-method-capi_15b36b869c7be405"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L4620)

  **Call shape [`mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L4620):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_set_error_api(input_pool input_version)
  ```

  **C implementation:** [mongoc-client-pool.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-623)

  Source: [mongoc-client-pool.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-71) · [LMX adapter: db.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4613)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5481b206882dc06e).

  <a id="reading-method-capi_5481b206882dc06e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/db.lm2#L9478)

  **Call shape [`mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/db.lm2#L9478):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_session_get_transaction_state(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1227)

  Source: [mongoc-client-session.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-164) · [LMX adapter: db.lm2:9472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9472) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:9472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9472)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_56ed968b3d0d68e1).

  <a id="reading-method-capi_56ed968b3d0d68e1"></a>

  [Explore: How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en)

- [`db.document\mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L5294)

  **Call shape [`mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L5294):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_apm_callbacks(input_client input_callbacks input_context)
  ```

  **C implementation:** [mongoc-client.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2379)

  Source: [mongoc-client.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-235) · [LMX adapter: db.lm2:5284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5284) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5284)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c5ef1c28e1aa192d).

  <a id="reading-method-capi_c5ef1c28e1aa192d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L5063)

  **Upstream usage excerpt:**

  ```c
  client = mongoc_client_new_from_uri(uri);
  if (!client) {
     return EXIT_FAILURE;
  }

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  collection = mongoc_client_get_collection(client, "test", collection_name);
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_client_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L5063):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_error_api(input_client input_version)
  ```

  **C implementation:** [mongoc-client.c:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2497)

  Source: [mongoc-client.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-256) · [LMX adapter: db.lm2:5055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5055) · [example-client.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75c7394486279335).

  <a id="reading-method-capi_75c7394486279335"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_cursor_error`](../../docs/core_catalog/bindings/db.lm2#L6033)

  **Upstream usage excerpt:**

  ```c
     str = bson_as_canonical_extended_json(doc, NULL);
     fprintf(stdout, "%s\n", str);
     bson_free(str);
  }

  if (mongoc_cursor_error(cursor, &error)) {
     fprintf(stderr, "Cursor Failure: %s\n", error.message);
     return EXIT_FAILURE;
  }

  bson_destroy(&query);
  mongoc_cursor_destroy(cursor);
  mongoc_collection_destroy(collection);
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_cursor_error`](../../docs/core_catalog/bindings/db.lm2#L6033):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_error(input_cursor input_error)
  ```

  <a id="worked-capi_509a5949dbd3451c"></a>
  **LMX example · `mongoc_cursor_error`**

  error is a writable bson_error_t. cursor has already returned false from cursor_next.

  ```lm2
  error :document.bson\mongo_c_driver\bson_error_t
  db.document\mongo_c_driver\mongoc_cursor_error(cursor @error)
  ```

  No error means the cursor is exhausted. An error means the result is incomplete; previously seen documents do not prove the query completed.

  **C implementation:** [mongoc-cursor.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1013)

  Source: [mongoc-cursor.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-50) · [LMX adapter: db.lm2:6024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6024) · [example-client.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_509a5949dbd3451c).

  <a id="reading-method-capi_509a5949dbd3451c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_cursor_error_document`](../../docs/core_catalog/bindings/db.lm2#L6050)

  **Call shape [`mongoc_cursor_error_document`](../../docs/core_catalog/bindings/db.lm2#L6050):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_error_document(input_cursor input_error input_doc)
  ```

  **C implementation:** [mongoc-cursor.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1022)

  Source: [mongoc-cursor.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-53) · [LMX adapter: db.lm2:6038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6038) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:6038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6038)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d34c089574bef056).

  <a id="reading-method-capi_d34c089574bef056"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_error_has_label`](../../docs/core_catalog/bindings/db.lm2#L1551)

  **Call shape [`mongoc_error_has_label`](../../docs/core_catalog/bindings/db.lm2#L1551):**

  ```lm2
  db.document\mongo_c_driver\mongoc_error_has_label(input_reply input_label)
  ```

  <a id="worked-capi_48591b72c79465ab"></a>
  **LMX example · `mongoc_error_has_label`**

  Record the answer from `mongoc_error_has_label` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_error_has_label(reply label)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-error.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-error.c&lang=en#line-28)

  Source: [mongoc-error.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-error.h&lang=en#line-147) · [LMX adapter: db.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1543) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1543)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_48591b72c79465ab).

  <a id="reading-method-capi_48591b72c79465ab"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/db.lm2#L7410)

  **Call shape [`mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/db.lm2#L7410):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_stream_error(input_stream input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-502)

  Source: [mongoc-gridfs-bucket.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-87) · [LMX adapter: db.lm2:7402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7402) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:7402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7402)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ade3cf8977618f4).

  <a id="reading-method-capi_4ade3cf8977618f4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/db.lm2#L6763)

  **Call shape [`mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/db.lm2#L6763):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_error(input_file input_error)
  ```

  **C implementation:** [mongoc-gridfs-file.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-1072)

  Source: [mongoc-gridfs-file.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-92) · [LMX adapter: db.lm2:6755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6755) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6755)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_19f62e21b1e4b562).

  <a id="reading-method-capi_19f62e21b1e4b562"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/db.lm2#L6708)

  **Call shape [`mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/db.lm2#L6708):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_list_error(input_list input_error)
  ```

  **C implementation:** [mongoc-gridfs-file-list.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=en#line-113)

  Source: [mongoc-gridfs-file-list.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=en#line-39) · [LMX adapter: db.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6700) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6700)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_798be01c7b047a53).

  <a id="reading-method-capi_798be01c7b047a53"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_rand_status`](../../docs/core_catalog/bindings/db.lm2#L8105)

  **Call shape [`mongoc_rand_status`](../../docs/core_catalog/bindings/db.lm2#L8105):**

  ```lm2
  db.document\mongo_c_driver\mongoc_rand_status()
  ```

  **C implementation — source variants:** [mongoc-rand-cng.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=en#line-76) · [mongoc-rand-common-crypto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=en#line-49) · [mongoc-rand-openssl.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=en#line-60)

  Source: [mongoc-rand.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=en#line-35) · [LMX adapter: db.lm2:8088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8088)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa97a6e93ce7672e).

  <a id="reading-method-capi_aa97a6e93ce7672e"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L1352)

  **Upstream usage excerpt:**

  ```c

  if (argc > 2) {
     collection_name = argv[2];
  }

  uri = mongoc_uri_new_with_error(uri_string, &error);
  if (!uri) {
     fprintf(stderr,
             "failed to parse URI\n"
             "error message: %s\n",
             error.message);
     return EXIT_FAILURE;
  }
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L1352):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_new_with_error(input_uri_string input_error)
  ```

  **C implementation:** [mongoc-uri.c:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2358)

  Source: [mongoc-uri.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-105) · [LMX adapter: db.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1344) · [example-client.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e33c45ffe6c1d02d).

  <a id="reading-method-capi_e33c45ffe6c1d02d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\void`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_128612db227d4819)

  Given a `bson_error_t` pointer l-value, ensure that it is non-null, and clear any error value that it might hold.

  **Call form `void`:** result: C type needs a resolved declaration

  <details>
  <summary>Details from the library documentation</summary>

  note: This macro is not valid in C++ because it relies on C99 compound literal semantics

  </details>

  Source: [error.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-71) · [LMX description: databases_mongo_c_driver.lmx:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2704) · [error.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-83) · [LMX description: databases_mongo_c_driver.lmx:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2704)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_128612db227d4819).

  <a id="reading-method-capi_128612db227d4819"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
