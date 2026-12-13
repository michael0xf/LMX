# Monitoring and diagnostics

Monitoring and diagnostics — the libbson and MongoDB C Driver libraries.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson and MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L932) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-monitoring"></a>
## Monitoring and diagnostics

APM callbacks receive command, connection and server-state events. Accessors inspect an event already delivered; logging options control message levels and output.

### Command events

| Arguments | Meaning and use |
| --- | --- |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `event`, `callbacks`, `cb` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10032)

  **Call shape [`mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10032):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_command_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-487)

  Source: [mongoc-apm.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-153) · [LMX adapter: db.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10026)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3c25e7fd3de509e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10077)

  **Call shape [`mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10077):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-553)

  Source: [mongoc-apm.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-184) · [LMX adapter: db.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10071)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_104b0cfdb8e92829).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10038)

  **Call shape [`mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10038):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_database_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-560)

  Source: [mongoc-apm.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-156) · [LMX adapter: db.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10026)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8731eb450d668384).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10049)

  command-failed event fields

  **Call shape [`mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10049):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_duration(input_event)
  ```

  <a id="worked-capi_70b9d642ad945b16"></a>
  **LMX example · `mongoc_apm_command_failed_get_duration`**

  Compare the result of `mongoc_apm_command_failed_get_duration` with a reference value `expected` of the same type.

  ```lm2
  int64_t: observed := db\document\mongo_c_driver\mongoc_apm_command_failed_get_duration(event)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [mongoc-apm.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-480)

  Source: [mongoc-apm.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-477) · [mongoc-apm.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-150) · [LMX adapter: db.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10042)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_70b9d642ad945b16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1723)

  **Call shape [`mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1723):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_error(input_event input_error)
  ```

  **C implementation:** [mongoc-apm.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-494)

  Source: [mongoc-apm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-160) · [LMX adapter: db.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1715) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1715)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2e34e880e249bfc2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10107)

  **Call shape [`mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10107):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-520)

  Source: [mongoc-apm.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-172) · [LMX adapter: db.lm2:10101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10101)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0e453a690290f84c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10055)

  **Call shape [`mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10055):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_operation_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-513)

  Source: [mongoc-apm.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-169) · [LMX adapter: db.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10042)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4f95b950faa673bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10097)

  **Call shape [`mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10097):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_reply(input_event)
  ```

  **C implementation:** [mongoc-apm.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-500)

  Source: [mongoc-apm.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-163) · [LMX adapter: db.lm2:10091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10091)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ce6e98aa5947e152).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10061)

  **Call shape [`mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10061):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_request_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-506)

  Source: [mongoc-apm.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-166) · [LMX adapter: db.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10042)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4fb5c231417fb527).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10067)

  **Call shape [`mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10067):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_server_connection_id_int64(input_event)
  ```

  **C implementation:** [mongoc-apm.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-546)

  Source: [mongoc-apm.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-181) · [LMX adapter: db.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10042)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_99d23ae307761f7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10117)

  **Call shape [`mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10117):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_server_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-527)

  Source: [mongoc-apm.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-175) · [LMX adapter: db.lm2:10111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10111)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7e69f9c54876d559).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10087)

  **Call shape [`mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10087):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_service_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-534)

  Source: [mongoc-apm.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-178) · [LMX adapter: db.lm2:10081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10081)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bcb14e4301dbef5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/db.lm2#L10187)

  command-started event fields

  **Call shape [`mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/db.lm2#L10187):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_command(input_event)
  ```

  **C implementation:** [mongoc-apm.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-321)

  Source: [mongoc-apm.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-318) · [mongoc-apm.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-81) · [LMX adapter: db.lm2:10180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10180)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab08c750a47076ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10128)

  **Call shape [`mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10128):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_command_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-335)

  Source: [mongoc-apm.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-87) · [LMX adapter: db.lm2:10122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a23a3b945e3b1ac8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L10166)

  **Call shape [`mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L10166):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-389)

  Source: [mongoc-apm.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-108) · [LMX adapter: db.lm2:10160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10160)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_479bc2b5f79af752).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10134)

  **Call shape [`mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10134):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_database_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-328)

  Source: [mongoc-apm.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-84) · [LMX adapter: db.lm2:10122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8ff11d8c0cda93d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L10197)

  **Call shape [`mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L10197):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-356)

  Source: [mongoc-apm.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-96) · [LMX adapter: db.lm2:10191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10191)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a1394a5e29b4df64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10144)

  **Call shape [`mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10144):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_operation_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-349)

  Source: [mongoc-apm.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-93) · [LMX adapter: db.lm2:10138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54944aad14b09c2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10150)

  **Call shape [`mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10150):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_request_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-342)

  Source: [mongoc-apm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-90) · [LMX adapter: db.lm2:10138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5eef23bfe08495e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10156)

  **Call shape [`mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10156):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_server_connection_id_int64(input_event)
  ```

  **C implementation:** [mongoc-apm.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-382)

  Source: [mongoc-apm.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-105) · [LMX adapter: db.lm2:10138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_418196d6c8b8f834).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10207)

  **Call shape [`mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10207):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_server_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-363)

  Source: [mongoc-apm.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-99) · [LMX adapter: db.lm2:10201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10201)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d08a07eaaaf7f2fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10176)

  **Call shape [`mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10176):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_service_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-370)

  Source: [mongoc-apm.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-102) · [LMX adapter: db.lm2:10170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10170)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec20511642a825d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10218)

  **Call shape [`mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10218):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_command_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-412)

  Source: [mongoc-apm.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-120) · [LMX adapter: db.lm2:10212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10212)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cbd106329929357e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L10263)

  **Call shape [`mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L10263):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-471)

  Source: [mongoc-apm.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-144) · [LMX adapter: db.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10257)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_628354e021753bdd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10224)

  **Call shape [`mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10224):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_database_name(input_event)
  ```

  **C implementation:** [mongoc-apm.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-418)

  Source: [mongoc-apm.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-123) · [LMX adapter: db.lm2:10212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10212)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_077043f0e37eede6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10235)

  command-succeeded event fields

  **Call shape [`mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10235):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_duration(input_event)
  ```

  **C implementation:** [mongoc-apm.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-398)

  Source: [mongoc-apm.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-395) · [mongoc-apm.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-114) · [LMX adapter: db.lm2:10228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_53181e5f2f962e98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L10293)

  **Call shape [`mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L10293):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-438)

  Source: [mongoc-apm.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-132) · [LMX adapter: db.lm2:10287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10287)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b4f6509c7d99d288).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10241)

  **Call shape [`mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10241):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_operation_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-431)

  Source: [mongoc-apm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-129) · [LMX adapter: db.lm2:10228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c844704fcbdec5cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10283)

  **Call shape [`mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10283):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_reply(input_event)
  ```

  **C implementation:** [mongoc-apm.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-405)

  Source: [mongoc-apm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-117) · [LMX adapter: db.lm2:10277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10277)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f2ec201afc3df51d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10247)

  **Call shape [`mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10247):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_request_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-424)

  Source: [mongoc-apm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-126) · [LMX adapter: db.lm2:10228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f35c718de006b421).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10253)

  **Call shape [`mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10253):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_server_connection_id_int64(input_event)
  ```

  **C implementation:** [mongoc-apm.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-464)

  Source: [mongoc-apm.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-141) · [LMX adapter: db.lm2:10228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10228)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_18ad5230b87c0b10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10303)

  **Call shape [`mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10303):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_server_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-445)

  Source: [mongoc-apm.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-135) · [LMX adapter: db.lm2:10297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10297)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec33d3a25c0d1669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10273)

  **Call shape [`mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10273):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_service_id(input_event)
  ```

  **C implementation:** [mongoc-apm.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-452)

  Source: [mongoc-apm.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-138) · [LMX adapter: db.lm2:10267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10267)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_26a45794fada58d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L2956)

  **Call shape [`mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L2956):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_command_failed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-839)

  Source: [mongoc-apm.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-346) · [LMX adapter: db.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2950)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d506ccaea5a16c10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/db.lm2#L2967)

  **Call shape [`mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/db.lm2#L2967):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_command_started_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-825)

  Source: [mongoc-apm.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-340) · [LMX adapter: db.lm2:2961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2961)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75a340d83ae92a78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L2978)

  **Call shape [`mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L2978):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_command_succeeded_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-832)

  Source: [mongoc-apm.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-343) · [LMX adapter: db.lm2:2972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2972)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_011eb3122d341450).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Server and topology events

| Arguments | Meaning and use |
| --- | --- |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `event`, `callbacks`, `cb`, `topology_id`, `td`, `description` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10314)

  **Call shape [`mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10314):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-597)

  Source: [mongoc-apm.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-202) · [LMX adapter: db.lm2:10308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9addff9c624e0434).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10325)

  server-changed event fields

  **Call shape [`mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10325):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-569)

  Source: [mongoc-apm.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-566) · [mongoc-apm.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-190) · [LMX adapter: db.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10318)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_645f0c752e0221a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L10335)

  **Call shape [`mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L10335):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_new_description(input_event)
  ```

  **C implementation:** [mongoc-apm.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-590)

  Source: [mongoc-apm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-199) · [LMX adapter: db.lm2:10329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10329)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6b6e61b4dcae919f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L10341)

  **Call shape [`mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L10341):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_previous_description(input_event)
  ```

  **C implementation:** [mongoc-apm.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-583)

  Source: [mongoc-apm.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-196) · [LMX adapter: db.lm2:10329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10329)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c69f64ed4bd26089).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1735)

  **Call shape [`mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1735):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-576)

  Source: [mongoc-apm.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-193) · [LMX adapter: db.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1728)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3c735dbe8d11fe1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10351)

  **Call shape [`mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10351):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_closed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-643)

  Source: [mongoc-apm.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-226) · [LMX adapter: db.lm2:10346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10346)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7c01c707a06727ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10361)

  server-closed event fields

  **Call shape [`mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10361):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_closed_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-629)

  Source: [mongoc-apm.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-626) · [mongoc-apm.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-220) · [LMX adapter: db.lm2:10355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10355)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_83e363de0b0a4cb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1746)

  **Call shape [`mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1746):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_closed_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-636)

  Source: [mongoc-apm.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-223) · [LMX adapter: db.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1740)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cb2815feed0e162e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10383)

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10383):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_awaited(input_event)
  ```

  **C implementation:** [mongoc-apm.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-799)

  Source: [mongoc-apm.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-307) · [LMX adapter: db.lm2:10377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10377)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc46525587d23358).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10393)

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10393):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-793)

  Source: [mongoc-apm.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-304) · [LMX adapter: db.lm2:10387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10387)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8b35acf7d7471b08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10373)

  heartbeat-failed event fields

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10373):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_duration(input_event)
  ```

  **C implementation:** [mongoc-apm.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-772)

  Source: [mongoc-apm.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-769) · [mongoc-apm.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-295) · [LMX adapter: db.lm2:10366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10366)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_904c5bab6e2a47f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1759)

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1759):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_error(input_event input_error)
  ```

  **C implementation:** [mongoc-apm.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-779)

  Source: [mongoc-apm.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-298) · [LMX adapter: db.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1751) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1751)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfb957185656c8cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10403)

  **Call shape [`mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10403):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-786)

  Source: [mongoc-apm.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-301) · [LMX adapter: db.lm2:10397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10397)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c1f8ee6526dd23c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10414)

  **Call shape [`mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10414):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_awaited(input_event)
  ```

  **C implementation:** [mongoc-apm.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-727)

  Source: [mongoc-apm.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-271) · [LMX adapter: db.lm2:10408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10408)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec4c767fec238a32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L10424)

  **Call shape [`mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L10424):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-721)

  Source: [mongoc-apm.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-268) · [LMX adapter: db.lm2:10418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10418)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7f4ba98f65c7357c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L10435)

  heartbeat-started event field

  **Call shape [`mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L10435):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-714)

  Source: [mongoc-apm.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-711) · [mongoc-apm.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-265) · [LMX adapter: db.lm2:10428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10428)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a4b38cf0193d7633).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10457)

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10457):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_awaited(input_event)
  ```

  **C implementation:** [mongoc-apm.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-763)

  Source: [mongoc-apm.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-289) · [LMX adapter: db.lm2:10451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10451)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f1df8ad575f471c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L10467)

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L10467):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-757)

  Source: [mongoc-apm.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-286) · [LMX adapter: db.lm2:10461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10461)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4582671ae5e58571).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10447)

  heartbeat-succeeded event fields

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10447):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_duration(input_event)
  ```

  **C implementation:** [mongoc-apm.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-736)

  Source: [mongoc-apm.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-733) · [mongoc-apm.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-277) · [LMX adapter: db.lm2:10440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10440)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6c92aed4bb081b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L10487)

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L10487):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-750)

  Source: [mongoc-apm.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-283) · [LMX adapter: db.lm2:10481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10481)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8018729f687f3023).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10477)

  **Call shape [`mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10477):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_reply(input_event)
  ```

  **C implementation:** [mongoc-apm.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-743)

  Source: [mongoc-apm.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-280) · [LMX adapter: db.lm2:10471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10471)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6371fc992ffdfba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L10498)

  **Call shape [`mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L10498):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_opening_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-620)

  Source: [mongoc-apm.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-214) · [LMX adapter: db.lm2:10492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10492)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c603487cf04d0aca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/db.lm2#L10509)

  server-opening event fields

  **Call shape [`mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/db.lm2#L10509):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_opening_get_host(input_event)
  ```

  **C implementation:** [mongoc-apm.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-606)

  Source: [mongoc-apm.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-603) · [mongoc-apm.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-208) · [LMX adapter: db.lm2:10502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10502)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d34b786d42d5ae64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1771)

  **Call shape [`mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1771):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_opening_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-613)

  Source: [mongoc-apm.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-211) · [LMX adapter: db.lm2:1764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1764)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6d345b45a5510e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L2989)

  **Call shape [`mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L2989):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_changed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-845)

  Source: [mongoc-apm.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-349) · [LMX adapter: db.lm2:2983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2983)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec36803b72bcc82d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L3000)

  **Call shape [`mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L3000):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_closed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-859)

  Source: [mongoc-apm.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-355) · [LMX adapter: db.lm2:2994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2994)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5ba7290b7ff72c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L3011)

  **Call shape [`mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L3011):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_heartbeat_failed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-903)

  Source: [mongoc-apm.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-375) · [LMX adapter: db.lm2:3005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3005)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_21f0dc89209f8bea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/db.lm2#L3022)

  **Call shape [`mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/db.lm2#L3022):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_heartbeat_started_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-887)

  Source: [mongoc-apm.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-367) · [LMX adapter: db.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3016)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c358aa735521cdfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L3033)

  **Call shape [`mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L3033):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_heartbeat_succeeded_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-895)

  Source: [mongoc-apm.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-371) · [LMX adapter: db.lm2:3027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3027)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3359ff9d6c7f14ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L3044)

  **Call shape [`mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L3044):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_opening_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-852)

  Source: [mongoc-apm.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-352) · [LMX adapter: db.lm2:3038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3038)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d34f4c0bd35acd42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L3055)

  **Call shape [`mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L3055):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_topology_changed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-866)

  Source: [mongoc-apm.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-358) · [LMX adapter: db.lm2:3049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3049)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfcb1559df73057e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L3066)

  **Call shape [`mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L3066):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_topology_closed_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-880)

  Source: [mongoc-apm.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-364) · [LMX adapter: db.lm2:3060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3060)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2f139a042f6245ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L3077)

  **Call shape [`mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L3077):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_topology_opening_cb(input_callbacks input_cb)
  ```

  **C implementation:** [mongoc-apm.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-873)

  Source: [mongoc-apm.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-361) · [LMX adapter: db.lm2:3071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-3071)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6062ed31ab24ebb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10520)

  **Call shape [`mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10520):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_changed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-673)

  Source: [mongoc-apm.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-241) · [LMX adapter: db.lm2:10514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10514)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fa4fa419b580e325).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L10530)

  **Call shape [`mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L10530):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_changed_get_new_description(input_event)
  ```

  **C implementation:** [mongoc-apm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-666)

  Source: [mongoc-apm.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-238) · [LMX adapter: db.lm2:10524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10524)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7f719445bc858ec4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L10536)

  **Call shape [`mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L10536):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_changed_get_previous_description(input_event)
  ```

  **C implementation:** [mongoc-apm.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-659)

  Source: [mongoc-apm.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-235) · [LMX adapter: db.lm2:10524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10524)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_520834008e11be2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1784)

  topology-changed event fields

  **Call shape [`mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1784):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_changed_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-652)

  Source: [mongoc-apm.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-649) · [mongoc-apm.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-232) · [LMX adapter: db.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1776)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5df079f13f0bfc38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10547)

  **Call shape [`mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10547):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_closed_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-705)

  Source: [mongoc-apm.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-259) · [LMX adapter: db.lm2:10541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10541)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fa583c69ac6875e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1797)

  topology-closed event field

  **Call shape [`mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1797):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_closed_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-698)

  Source: [mongoc-apm.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-695) · [mongoc-apm.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-256) · [LMX adapter: db.lm2:1789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1789)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_683e9b8fc2be4fb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L10558)

  **Call shape [`mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L10558):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_opening_get_context(input_event)
  ```

  **C implementation:** [mongoc-apm.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-689)

  Source: [mongoc-apm.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-250) · [LMX adapter: db.lm2:10552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10552)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3bc219417e47e33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1810)

  topology-opening event field

  **Call shape [`mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1810):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_opening_get_topology_id(input_event input_topology_id)
  ```

  **C implementation:** [mongoc-apm.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-682)

  Source: [mongoc-apm.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-679) · [mongoc-apm.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-247) · [LMX adapter: db.lm2:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1802)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4a761ec6f907b71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L7193)

  **Call shape [`mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L7193):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_deprecation_errors(input_api input_deprecation_errors)
  ```

  **C implementation:** [mongoc-server-api.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-92)

  Source: [mongoc-server-api.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-52) · [LMX adapter: db.lm2:7187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7187)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45aac773c2a98428).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L11214)

  **Call shape [`mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L11214):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_deprecation_errors(input_api)
  ```

  **C implementation:** [mongoc-server-api.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=en#line-99)

  Source: [mongoc-server-api.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=en#line-55) · [LMX adapter: db.lm2:11209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11209)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9ec535bed12be008).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L12742)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L12742):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_destroy(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_topology_description_destroy --

  Destroy allocated resources within @description and free
  .

  </details>

  **C implementation:** [mongoc-topology-description.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-256)

  Source: [mongoc-topology-description.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-239) · [mongoc-topology-description.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-34) · [LMX adapter: db.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12736)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44f0f1f1991e0ceb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/db.lm2#L2053)

  **Call shape [`mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/db.lm2#L2053):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_get_servers(input_td input_n)
  ```

  **C implementation:** [mongoc-topology-description.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2660)

  Source: [mongoc-topology-description.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-50) · [LMX adapter: db.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_13c1201846a3ef0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/db.lm2#L2041)

  --------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/db.lm2#L2041):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_has_readable_server(input_td input_prefs)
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

  Source: [mongoc-topology-description.c:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2553) · [mongoc-topology-description.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-40) · [LMX adapter: db.lm2:2032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2032)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4409cbe3aaf80f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/db.lm2#L11442)

  --------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/db.lm2#L11442):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_has_writable_server(input_td)
  ```

  <a id="worked-capi_f64970a89ff9f956"></a>
  **LMX example · `mongoc_topology_description_has_writable_server`**

  Record the answer from `mongoc_topology_description_has_writable_server` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_topology_description_has_writable_server(td)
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

  Source: [mongoc-topology-description.c:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2580) · [mongoc-topology-description.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-44) · [LMX adapter: db.lm2:11436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11436)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f64970a89ff9f956).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L11421)

  -------------------------------------------------------------------------

  **Result:** A copy of a topology description that you must destroy with
  mongoc_topology_description_destroy, or NULL if @description is NULL.

  Side effects:
  None.

  -------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L11421):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_new_copy(input_description)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_topology_description_new_copy --

  Allocates a new topology description and deep-copies @description to it
  using _mongoc_topology_description_copy_to.

  </details>

  **C implementation:** [mongoc-topology-description.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-189)

  Source: [mongoc-topology-description.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-171) · [mongoc-topology-description.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-37) · [LMX adapter: db.lm2:11412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11412)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d9f5da588ceb4202).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_type`](../../docs/core_catalog/bindings/db.lm2#L11432)

  --------------------------------------------------------------------------

  **Result:** A string.

  --------------------------------------------------------------------------

  **Call shape [`mongoc_topology_description_type`](../../docs/core_catalog/bindings/db.lm2#L11432):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_type(input_td)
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

  Source: [mongoc-topology-description.c:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=en#line-2605) · [mongoc-topology-description.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=en#line-47) · [LMX adapter: db.lm2:11425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11425)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11de3238f4b33ac9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L11526)

  **Call shape [`mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L11526):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_server_monitoring_mode(input_uri)
  ```

  **C implementation:** [mongoc-uri.c:2928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2928)

  Source: [mongoc-uri.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-243) · [LMX adapter: db.lm2:11484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11484) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9c544cb3bfb8288f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L7762)

  **Call shape [`mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L7762):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_server_monitoring_mode(input_uri input_value)
  ```

  **C implementation:** [mongoc-uri.c:2937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2937)

  Source: [mongoc-uri.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-246) · [LMX adapter: db.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7726) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7a8e12f17471534a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Logging

| Arguments | Meaning and use |
| --- | --- |
| `client`, `pool` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `out` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `entry`, `user_data`, `log_func` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |
| `opts`, `log_level`, `level`, `component`, `log_domain`, `name`, `out`, `message` | Logging component and level, message and document-length limit. Format supplies the template for a formatted message. |

- [`db\document\mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L4771)

  **Call shape [`mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L4771):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_structured_log_opts(input_pool input_opts)
  ```

  **C implementation:** [mongoc-client-pool.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-600)

  Source: [mongoc-client-pool.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-85) · [LMX adapter: db.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4763)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9266e7bd02211d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L5369)

  **Call shape [`mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L5369):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_structured_log_opts(input_client input_opts)
  ```

  **C implementation:** [mongoc-client.c:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2396)

  Source: [mongoc-client.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-238) · [LMX adapter: db.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5360) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5360)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_183d734058115063).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8978f1b99abc518f)

  **Call form `mongoc_log`:** variadic arguments require a finite typed specialization

  **C implementation:** [mongoc-log.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-99)

  Source: [mongoc-log.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-95) · [LMX description: databases_mongo_c_driver.lmx:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2179)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8978f1b99abc518f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_default_handler`](../../docs/core_catalog/bindings/db.lm2#L1566)

  **Call shape [`mongoc_log_default_handler`](../../docs/core_catalog/bindings/db.lm2#L1566):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_default_handler(input_log_level input_log_domain input_message input_user_data)
  ```

  **C implementation:** [mongoc-log.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-152)

  Source: [mongoc-log.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-99) · [LMX adapter: db.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1556)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1edafb8330d16ba1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_level_str`](../../docs/core_catalog/bindings/db.lm2#L8881)

  **Call shape [`mongoc_log_level_str`](../../docs/core_catalog/bindings/db.lm2#L8881):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_level_str(input_log_level)
  ```

  **C implementation:** [mongoc-log.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-128)

  Source: [mongoc-log.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-109) · [LMX adapter: db.lm2:8876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8876) · [mongoc-log.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-104) · [LMX adapter: db.lm2:8876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8876)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c55f9af925ed001).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_set_handler`](../../docs/core_catalog/bindings/db.lm2#L1551)

  **Call shape [`mongoc_log_set_handler`](../../docs/core_catalog/bindings/db.lm2#L1551):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_set_handler(input_log_func input_user_data)
  ```

  **C implementation:** [mongoc-log.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-58)

  Source: [mongoc-log.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-78) · [LMX adapter: db.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1545) · [mongoc-log.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-72) · [LMX adapter: db.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1545)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d17eb64b3e65bed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_trace_disable`](../../docs/core_catalog/bindings/db.lm2#L9608)

  **Call shape [`mongoc_log_trace_disable`](../../docs/core_catalog/bindings/db.lm2#L9608):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_trace_disable()
  ```

  **C implementation:** [mongoc-log.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-84)

  Source: [mongoc-log.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-127) · [LMX adapter: db.lm2:9599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9599)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_22773c1dde78849c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_trace_enable`](../../docs/core_catalog/bindings/db.lm2#L9613)

  **Call shape [`mongoc_log_trace_enable`](../../docs/core_catalog/bindings/db.lm2#L9613):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_trace_enable()
  ```

  **C implementation:** [mongoc-log.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=en#line-75)

  Source: [mongoc-log.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=en#line-118) · [LMX adapter: db.lm2:9599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9599)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f4e6b89e79cd534f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/db.lm2#L11376)

  **Call shape [`mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/db.lm2#L11376):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_entry_get_component(input_entry)
  ```

  **C implementation:** [mongoc-structured-log.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-96)

  Source: [mongoc-structured-log.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-96) · [LMX adapter: db.lm2:11370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11370)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fcebe026dd85328e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/db.lm2#L11386)

  **Call shape [`mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/db.lm2#L11386):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_entry_get_level(input_entry)
  ```

  **C implementation:** [mongoc-structured-log.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-89)

  Source: [mongoc-structured-log.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-93) · [LMX adapter: db.lm2:11380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11380)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a9352d567c99cddf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/db.lm2#L11366)

  **Call shape [`mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/db.lm2#L11366):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_entry_get_message_string(input_entry)
  ```

  **C implementation:** [mongoc-structured-log.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-103)

  Source: [mongoc-structured-log.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-99) · [LMX adapter: db.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11360)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_071e624de1590e8a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/db.lm2#L11396)

  **Call shape [`mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/db.lm2#L11396):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_entry_message_as_bson(input_entry)
  ```

  **C implementation:** [mongoc-structured-log.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-75)

  Source: [mongoc-structured-log.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-90) · [LMX adapter: db.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11390)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_80d0b5252282a2a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/db.lm2#L9171)

  **Call shape [`mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/db.lm2#L9171):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_get_component_name(input_component)
  ```

  **C implementation:** [mongoc-structured-log.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-256)

  Source: [mongoc-structured-log.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-108) · [LMX adapter: db.lm2:9165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9165)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_169bdc8c27bf40f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/db.lm2#L9211)

  **Call shape [`mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/db.lm2#L9211):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_get_level_name(input_level)
  ```

  **C implementation:** [mongoc-structured-log.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-217)

  Source: [mongoc-structured-log.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-102) · [LMX adapter: db.lm2:9206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9206)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_793f9677499b851d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/db.lm2#L1450)

  **Call shape [`mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/db.lm2#L1450):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_get_named_component(input_name input_out)
  ```

  **C implementation:** [mongoc-structured-log.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-264)

  Source: [mongoc-structured-log.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-111) · [LMX adapter: db.lm2:1443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1443)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_112cb30210d42471).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/db.lm2#L1462)

  **Call shape [`mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/db.lm2#L1462):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_get_named_level(input_name input_out)
  ```

  **C implementation:** [mongoc-structured-log.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-225)

  Source: [mongoc-structured-log.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-105) · [LMX adapter: db.lm2:1455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1455)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b0c09d5fd8b972a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12731)

  **Call shape [`mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12731):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_destroy(input_opts)
  ```

  **C implementation:** [mongoc-structured-log.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-471)

  Source: [mongoc-structured-log.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-57) · [LMX adapter: db.lm2:12727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12727)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6ba2ba9d3821b267).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L11407)

  **Call shape [`mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L11407):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_get_max_document_length(input_opts)
  ```

  <a id="worked-capi_73d620024c460422"></a>
  **LMX example · `mongoc_structured_log_opts_get_max_document_length`**

  Compare the result of `mongoc_structured_log_opts_get_max_document_length` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := db\document\mongo_c_driver\mongoc_structured_log_opts_get_max_document_length(opts)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [mongoc-structured-log.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-280)

  Source: [mongoc-structured-log.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-81) · [LMX adapter: db.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11401)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_73d620024c460422).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L2027)

  **Call shape [`mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L2027):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_get_max_level_for_component(input_opts input_component)
  ```

  **C implementation:** [mongoc-structured-log.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-112)

  Source: [mongoc-structured-log.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-77) · [LMX adapter: db.lm2:2018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2018)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a22fd2430894424b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9578)

  **Call shape [`mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9578):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_new()
  ```

  **C implementation:** [mongoc-structured-log.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-450)

  Source: [mongoc-structured-log.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-54) · [LMX adapter: db.lm2:9573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9573)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8c3dbab88e47bbe).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/db.lm2#L7613)

  **Call shape [`mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/db.lm2#L7613):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_handler(input_opts input_log_func input_user_data)
  ```

  **C implementation:** [mongoc-structured-log.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-126)

  Source: [mongoc-structured-log.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-60) · [LMX adapter: db.lm2:7605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7605)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dd0a4cd2971a4310).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L7637)

  **Call shape [`mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L7637):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_document_length(input_opts input_max_document_length)
  ```

  **C implementation:** [mongoc-structured-log.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-286)

  Source: [mongoc-structured-log.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-87) · [LMX adapter: db.lm2:7630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7630)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eb17656c9044963b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/db.lm2#L12718)

  **Call shape [`mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/db.lm2#L12718):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_document_length_from_env(input_opts)
  ```

  **C implementation:** [mongoc-structured-log.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-297)

  Source: [mongoc-structured-log.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-84) · [LMX adapter: db.lm2:12713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12713)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6eb0d7e3d1b8a91e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/db.lm2#L7625)

  **Call shape [`mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/db.lm2#L7625):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_level_for_all_components(input_opts input_level)
  ```

  **C implementation:** [mongoc-structured-log.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-162)

  Source: [mongoc-structured-log.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-70) · [LMX adapter: db.lm2:7618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7618)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ffd28d9d9219c33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L7600)

  **Call shape [`mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L7600):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_level_for_component(input_opts input_component input_level)
  ```

  **C implementation:** [mongoc-structured-log.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-146)

  Source: [mongoc-structured-log.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-65) · [LMX adapter: db.lm2:7590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7590)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ce65948630b9636b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/db.lm2#L12723)

  **Call shape [`mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/db.lm2#L12723):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_levels_from_env(input_opts)
  ```

  **C implementation:** [mongoc-structured-log.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=en#line-337)

  Source: [mongoc-structured-log.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=en#line-74) · [LMX adapter: db.lm2:12713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-12713)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6bbdb8409c8c428b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Callback registration and event descriptions

| Arguments | Meaning and use |
| --- | --- |
| `self`, `client`, `pool`, `cursor`, `file`, `stream`, `session` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error`, `reply` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `self`, `callbacks`, `context` | An event or log entry to inspect; callbacks/cb/log_func configure handlers, while context/user_data supplies their user state. |

- [`db\document\mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/db.lm2#L11895)

  **Call shape [`mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/db.lm2#L11895):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_callbacks_destroy(input_callbacks)
  ```

  **C implementation:** [mongoc-apm.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-818)

  Source: [mongoc-apm.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-337) · [LMX adapter: db.lm2:11891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11891) · [mongoc-apm.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-818)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3063d78c813325e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/db.lm2#L9394)

  registering callbacks

  **Call shape [`mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/db.lm2#L9394):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_callbacks_new()
  ```

  **C implementation:** [mongoc-apm.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-809)

  Source: [mongoc-apm.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=en#line-804) · [mongoc-apm.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=en#line-334) · [LMX adapter: db.lm2:9388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9388)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6906fcce22f8ed7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/db.lm2#L1825)

  Returns true if there was a top-level error.

  **Call shape [`mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/db.lm2#L1825):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_error(input_self input_error)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1055)

  Source: [mongoc-bulkwrite.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1053) · [mongoc-bulkwrite.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-102) · [LMX adapter: db.lm2:1815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1815)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d123cac60f123bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/db.lm2#L10636)

  **Call shape [`mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/db.lm2#L10636):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_errorreply(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1082)

  Source: [mongoc-bulkwrite.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-123) · [LMX adapter: db.lm2:10630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10630)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45dd3cc26dd97dde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/db.lm2#L10642)

  **Call shape [`mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/db.lm2#L10642):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_writeconcernerrors(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1075)

  Source: [mongoc-bulkwrite.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-120) · [LMX adapter: db.lm2:10630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10630)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cd2b398345fe6443).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/db.lm2#L10648)

  **Call shape [`mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/db.lm2#L10648):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_writeerrors(input_self)
  ```

  **C implementation:** [mongoc-bulkwrite.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=en#line-1068)

  Source: [mongoc-bulkwrite.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=en#line-111) · [LMX adapter: db.lm2:10630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10630)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_40b93cc63b24a2f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/db.lm2#L1842)

  **Call shape [`mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/db.lm2#L1842):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_error_document(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [mongoc-change-stream.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-593)

  Source: [mongoc-change-stream.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=en#line-40) · [LMX adapter: db.lm2:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1830) · [mongoc-change-stream.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=en#line-593)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5cadda12788d775d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/db.lm2#L2165)

  **Call shape [`mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/db.lm2#L2165):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new_from_uri_with_error(input_uri input_error)
  ```

  **C implementation:** [mongoc-client.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1069)

  Source: [mongoc-client.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-112) · [LMX adapter: db.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2156) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2156)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81855399b14df7b7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L2152)

  **Call shape [`mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L2152):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_new_with_error(input_uri input_error)
  ```

  **C implementation:** [mongoc-client-pool.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-149)

  Source: [mongoc-client-pool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-45) · [LMX adapter: db.lm2:2143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2143) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:2143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2143)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0cddf4d5eb02404f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L4785)

  **Call shape [`mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L4785):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_apm_callbacks(input_pool input_callbacks input_context)
  ```

  **C implementation:** [mongoc-client-pool.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-572)

  Source: [mongoc-client-pool.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-68) · [LMX adapter: db.lm2:4776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4776)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15b36b869c7be405).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L4718)

  **Call shape [`mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L4718):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_error_api(input_pool input_version)
  ```

  **C implementation:** [mongoc-client-pool.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=en#line-623)

  Source: [mongoc-client-pool.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=en#line-71) · [LMX adapter: db.lm2:4711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-4711)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5481b206882dc06e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/db.lm2#L10717)

  **Call shape [`mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/db.lm2#L10717):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_transaction_state(input_session)
  ```

  **C implementation:** [mongoc-client-session.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=en#line-1227)

  Source: [mongoc-client-session.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=en#line-164) · [LMX adapter: db.lm2:10711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10711) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=en#line-75) · [LMX adapter: db.lm2:10711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10711)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_56ed968b3d0d68e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L5399)

  **Call shape [`mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L5399):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_apm_callbacks(input_client input_callbacks input_context)
  ```

  **C implementation:** [mongoc-client.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2379)

  Source: [mongoc-client.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-235) · [LMX adapter: db.lm2:5389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5389) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5389)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c5ef1c28e1aa192d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L5167)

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

  **Call shape [`mongoc_client_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L5167):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_error_api(input_client input_version)
  ```

  **C implementation:** [mongoc-client.c:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2497)

  Source: [mongoc-client.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-256) · [LMX adapter: db.lm2:5159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5159) · [example-client.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75c7394486279335).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_error`](../../docs/core_catalog/bindings/db.lm2#L6156)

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

  **Call shape [`mongoc_cursor_error`](../../docs/core_catalog/bindings/db.lm2#L6156):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_error(input_cursor input_error)
  ```

  **C implementation:** [mongoc-cursor.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1013)

  Source: [mongoc-cursor.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-50) · [LMX adapter: db.lm2:6147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6147) · [example-client.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_509a5949dbd3451c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_error_document`](../../docs/core_catalog/bindings/db.lm2#L6173)

  **Call shape [`mongoc_cursor_error_document`](../../docs/core_catalog/bindings/db.lm2#L6173):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_error_document(input_cursor input_error input_doc)
  ```

  **C implementation:** [mongoc-cursor.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=en#line-1022)

  Source: [mongoc-cursor.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=en#line-53) · [LMX adapter: db.lm2:6161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6161) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=en#line-116) · [LMX adapter: db.lm2:6161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6161)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d34c089574bef056).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cursor (databases)](https://en.wikipedia.org/wiki/Cursor_%28databases%29) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_error_has_label`](../../docs/core_catalog/bindings/db.lm2#L1627)

  **Call shape [`mongoc_error_has_label`](../../docs/core_catalog/bindings/db.lm2#L1627):**

  ```lm2
  db\document\mongo_c_driver\mongoc_error_has_label(input_reply input_label)
  ```

  <a id="worked-capi_48591b72c79465ab"></a>
  **LMX example · `mongoc_error_has_label`**

  Record the answer from `mongoc_error_has_label` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_error_has_label(reply label)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-error.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-error.c&lang=en#line-28)

  Source: [mongoc-error.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-error.h&lang=en#line-147) · [LMX adapter: db.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1619) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: db.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1619)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_48591b72c79465ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/db.lm2#L7545)

  **Call shape [`mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/db.lm2#L7545):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_stream_error(input_stream input_error)
  ```

  **C implementation:** [mongoc-gridfs-bucket.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=en#line-502)

  Source: [mongoc-gridfs-bucket.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=en#line-87) · [LMX adapter: db.lm2:7537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7537) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:7537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7537)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4ade3cf8977618f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/db.lm2#L6891)

  **Call shape [`mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/db.lm2#L6891):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_error(input_file input_error)
  ```

  **C implementation:** [mongoc-gridfs-file.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=en#line-1072)

  Source: [mongoc-gridfs-file.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=en#line-92) · [LMX adapter: db.lm2:6883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6883) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6883)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_19f62e21b1e4b562).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/db.lm2#L6836)

  **Call shape [`mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/db.lm2#L6836):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_list_error(input_list input_error)
  ```

  **C implementation:** [mongoc-gridfs-file-list.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=en#line-113)

  Source: [mongoc-gridfs-file-list.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=en#line-39) · [LMX adapter: db.lm2:6828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6828) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:6828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-6828)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_798be01c7b047a53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_rand_status`](../../docs/core_catalog/bindings/db.lm2#L9343)

  **Call shape [`mongoc_rand_status`](../../docs/core_catalog/bindings/db.lm2#L9343):**

  ```lm2
  db\document\mongo_c_driver\mongoc_rand_status()
  ```

  **C implementation — source variants:** [mongoc-rand-cng.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=en#line-76) · [mongoc-rand-common-crypto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=en#line-49) · [mongoc-rand-openssl.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=en#line-60)

  Source: [mongoc-rand.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=en#line-35) · [LMX adapter: db.lm2:9326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-9326)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa97a6e93ce7672e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L1426)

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

  **Call shape [`mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L1426):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new_with_error(input_uri_string input_error)
  ```

  **C implementation:** [mongoc-uri.c:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=en#line-2358)

  Source: [mongoc-uri.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=en#line-105) · [LMX adapter: db.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1418) · [example-client.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e33c45ffe6c1d02d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\void`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_128612db227d4819)

  Given a `bson_error_t` pointer l-value, ensure that it is non-null, and clear any error value that it might hold.

  **Call form `void`:** result: C type needs a resolved declaration

  <details>
  <summary>Details from the library documentation</summary>

  note: This macro is not valid in C++ because it relies on C99 compound literal semantics

  </details>

  Source: [error.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-71) · [LMX description: databases_mongo_c_driver.lmx:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2704) · [error.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-83) · [LMX description: databases_mongo_c_driver.lmx:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2704)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_128612db227d4819).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
