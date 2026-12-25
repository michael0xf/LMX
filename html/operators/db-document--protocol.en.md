# Protocol and network streams

Protocol and network streams — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db.document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-protocol"></a>
## Protocol and network streams

A wire message contains a header and fields for its opcode. Streams and sockets transport its bytes; RPC helpers inspect and populate message fields rather than executing collection queries themselves.

### Message headers

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `data`, `length`, `data_end` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `op_code`, `message_length`, `request_id`, `response_to` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

- [`db.document\mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/db.lm2#L8622)

  Get the msgHeader.messageLength field.

  **Call shape [`mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/db.lm2#L8622):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_header_get_message_length(input_rpc)
  ```

  <a id="worked-capi_9d335bcc48452874"></a>
  **LMX example · `mcd_rpc_header_get_message_length`**

  Compare the result of `mcd_rpc_header_get_message_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :int32_t db.document\mongo_c_driver\mcd_rpc_header_get_message_length(rpc)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [mcd-rpc.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1654)

  Source: [mcd-rpc.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-144) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-146) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9d335bcc48452874).

  <a id="reading-method-capi_9d335bcc48452874"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/db.lm2#L8628)

  Get the msgHeader.opCode field.

  **Call shape [`mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/db.lm2#L8628):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_header_get_op_code(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be called even if the RPC message is in an iovecs state.

  </details>

  **C implementation:** [mcd-rpc.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1675)

  Source: [mcd-rpc.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-156) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-160) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c28ffc060025f44).

  <a id="reading-method-capi_8c28ffc060025f44"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L8634)

  Get the msgHeader.requestId field.

  **Call shape [`mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L8634):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_header_get_request_id(input_rpc)
  ```

  **C implementation:** [mcd-rpc.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1661)

  Source: [mcd-rpc.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-148) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-150) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b6925fe5e7056540).

  <a id="reading-method-capi_b6925fe5e7056540"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/db.lm2#L8640)

  Get the msgHeader.responseTo field.

  **Call shape [`mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/db.lm2#L8640):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_header_get_response_to(input_rpc)
  ```

  **C implementation:** [mcd-rpc.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1668)

  Source: [mcd-rpc.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-152) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-154) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b2dbcd58b7798553).

  <a id="reading-method-capi_b2dbcd58b7798553"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/db.lm2#L2558)

  Set the msgHeader.messageLength field.

  **Call shape [`mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/db.lm2#L2558):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_header_set_message_length(input_rpc input_message_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the length of the field as part of msgHeader.messageLength.

  </details>

  **C implementation:** [mcd-rpc.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1683)

  Source: [mcd-rpc.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-162) · [LMX adapter: db.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2550) · [mcd-rpc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-166) · [LMX adapter: db.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2550)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_74085047935bf3f0).

  <a id="reading-method-capi_74085047935bf3f0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/db.lm2#L2613)

  Set the msgHeader.opCode field.

  **Call shape [`mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/db.lm2#L2613):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_header_set_op_code(input_rpc input_op_code)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the msgHeader.opCode field may be set more than once.

  Returns the length of the field as part of msgHeader.messageLength.

  </details>

  **C implementation:** [mcd-rpc.c:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1707)

  Source: [mcd-rpc.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-180) · [LMX adapter: db.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2605) · [mcd-rpc.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-186) · [LMX adapter: db.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2605)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_953e059d7c6e6d15).

  <a id="reading-method-capi_953e059d7c6e6d15"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/db.lm2#L2638)

  Set the msgHeader.requestId field.

  **Call shape [`mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/db.lm2#L2638):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_header_set_request_id(input_rpc input_request_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the length of the field as part of msgHeader.messageLength.

  </details>

  **C implementation:** [mcd-rpc.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1691)

  Source: [mcd-rpc.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-168) · [LMX adapter: db.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2630) · [mcd-rpc.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-172) · [LMX adapter: db.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2630)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3153448baa82d22a).

  <a id="reading-method-capi_3153448baa82d22a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/db.lm2#L2662)

  Set the msgHeader.responseTo field.

  **Call shape [`mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/db.lm2#L2662):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_header_set_response_to(input_rpc input_response_to)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the length of the field as part of msgHeader.messageLength.

  </details>

  **C implementation:** [mcd-rpc.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1699)

  Source: [mcd-rpc.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-174) · [LMX adapter: db.lm2:2654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2654) · [mcd-rpc.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-178) · [LMX adapter: db.lm2:2654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2654)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c9efb365e613ea63).

  <a id="reading-method-capi_c9efb365e613ea63"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/db.lm2#L10641)

  Destroy the given RPC message object.

  **Call shape [`mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/db.lm2#L10641):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_message_destroy(input_rpc)
  ```

  **C implementation:** [mcd-rpc.c:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1625)

  Source: [mcd-rpc.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-131) · [LMX adapter: db.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10636) · [mcd-rpc.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-133) · [LMX adapter: db.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10636)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_df1f6deaee02a757).

  <a id="reading-method-capi_df1f6deaee02a757"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/db.lm2#L1429)

  Convert the given array of bytes into an RPC message object. The RPC message object must be freed by `mcd_rpc_message_destroy`.

  **Call shape [`mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/db.lm2#L1429):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_message_from_data(input_data input_length input_data_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  valid input data. Useful for diagnosing failures.

  Note: the fields of the RPC message object are automatically converted from
  little endian to native endian.

  Returns the new RPC message object on success. Returns `NULL` on failure.

  </details>

  **C implementation:** [mcd-rpc.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-808)

  Source: [mcd-rpc.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-84) · [LMX adapter: db.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1418) · [mcd-rpc.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-96) · [LMX adapter: db.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1418)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8862386962221155).

  <a id="reading-method-capi_8862386962221155"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/db.lm2#L2512)

  The in-place version of `mcd_rpc_message_from_data`.

  **Call shape [`mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/db.lm2#L2512):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_message_from_data_in_place(input_rpc input_data input_length input_data_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `true` on success. Returns `false` on failure.

  </details>

  **C implementation:** [mcd-rpc.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-831)

  Source: [mcd-rpc.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-98) · [LMX adapter: db.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2500) · [mcd-rpc.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-104) · [LMX adapter: db.lm2:2500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2500)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5de83f5890a6eb80).

  <a id="reading-method-capi_5de83f5890a6eb80"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_message_new`](../../docs/core_catalog/bindings/db.lm2#L8147)

  Return an RPC message object in an initialized state whose fields will be set manually. The return value must be freed by `mcd_rpc_message_destroy`.

  **Call shape [`mcd_rpc_message_new`](../../docs/core_catalog/bindings/db.lm2#L8147):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_message_new()
  ```

  **C implementation:** [mcd-rpc.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1544)

  Source: [mcd-rpc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-126) · [LMX adapter: db.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8140) · [mcd-rpc.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-129) · [LMX adapter: db.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8140)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6524081d4ae553a).

  <a id="reading-method-capi_d6524081d4ae553a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_message_reset`](../../docs/core_catalog/bindings/db.lm2#L10647)

  Restore the given RPC message object to an initialized state.

  **Call shape [`mcd_rpc_message_reset`](../../docs/core_catalog/bindings/db.lm2#L10647):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_message_reset(input_rpc)
  ```

  **C implementation:** [mcd-rpc.c:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1637)

  Source: [mcd-rpc.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-135) · [LMX adapter: db.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10636) · [mcd-rpc.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-137) · [LMX adapter: db.lm2:10636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10636)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a5dc86266cdb730).

  <a id="reading-method-capi_1a5dc86266cdb730"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/db.lm2#L2698)

  Set the message length for the given RPC message object. Expected to be used in conjunction with the return values of setters.

  **Call shape [`mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/db.lm2#L2698):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_message_set_length(input_rpc input_value)
  ```

  **C implementation:** [mcd-rpc.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1647)

  Source: [mcd-rpc.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-139) · [LMX adapter: db.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2690) · [mcd-rpc.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-142) · [LMX adapter: db.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2690)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ba7b666dc1612ed).

  <a id="reading-method-capi_2ba7b666dc1612ed"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/db.lm2#L2732)

  Convert the given RPC message object into an array of iovec structures, putting the RPC message object in an iovecs state. The return value must be freed by `bson_free`.

  **Call shape [`mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/db.lm2#L2732):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_message_to_iovecs(input_rpc input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unless otherwise specified, it is undefined behavior to access any RPC
  message field when the object is in an iovecs state. Use
  `mcd_rpc_message_reset` to return the object to an initialized state before
  further reuse.

  The data layout of the iovec structures is consistent with the definition of
  `mongoc_iovec_t` as defined in `<mongoc/mongoc-iovec.h>`.

  length: if not `NULL`, `*length` is set to the number of iovec structures in
  the array.

  Returns the array of iovec structures on success. Returns `NULL` on failure.

  </details>

  **C implementation:** [mcd-rpc.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1449)

  Source: [mcd-rpc.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-106) · [LMX adapter: db.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2723) · [mcd-rpc.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-124) · [LMX adapter: db.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2723)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a49cfd854724cad).

  <a id="reading-method-capi_1a49cfd854724cad"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Protocol-operation fields

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `documents`, `documents_len`, `length`, `body`, `document_sequence`, `document_sequence_length`, `compressed_message`, `compressed_message_length` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `index`, `flags`, `flag_bits`, `kind`, `section_count`, `number_returned`, `starting_from`, `checksum` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

- [`db.document\mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L8570)

  Get the OP_COMPRESSED compressedMessage field.

  **Call shape [`mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L8570):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_get_compressed_message(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1744)

  Source: [mcd-rpc.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-209) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564) · [mcd-rpc.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-213) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8567c6972d2e0ad0).

  <a id="reading-method-capi_8567c6972d2e0ad0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/db.lm2#L8744)

  Get the length of the OP_COMPRESSED compressedMessage field.

  **Call shape [`mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/db.lm2#L8744):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_get_compressed_message_length(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1752)

  Source: [mcd-rpc.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-215) · [LMX adapter: db.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8738) · [mcd-rpc.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-219) · [LMX adapter: db.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a5025e5a724541a5).

  <a id="reading-method-capi_a5025e5a724541a5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L8782)

  Get the OP_COMPRESSED compressorId field.

  **Call shape [`mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L8782):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_get_compressor_id(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1736)

  Source: [mcd-rpc.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-203) · [LMX adapter: db.lm2:8776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8776) · [mcd-rpc.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-207) · [LMX adapter: db.lm2:8776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8776)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6e2127204b6c1eb4).

  <a id="reading-method-capi_6e2127204b6c1eb4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L8646)

  Get the OP_COMPRESSED originalOpcode field.

  **Call shape [`mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L8646):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_get_original_opcode(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  This function may be called even if the RPC message is in an iovecs state.

  </details>

  **C implementation:** [mcd-rpc.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1719)

  Source: [mcd-rpc.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-189) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-195) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eb0c3aa4bf82b688).

  <a id="reading-method-capi_eb0c3aa4bf82b688"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L8652)

  Get the OP_COMPRESSED uncompressedSize field.

  **Call shape [`mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L8652):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_get_uncompressed_size(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1728)

  Source: [mcd-rpc.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-197) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-201) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7bc1c0f8d9d9ec77).

  <a id="reading-method-capi_7bc1c0f8d9d9ec77"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L2473)

  Set the OP_COMPRESSED compressedMessage field.

  **Call shape [`mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L2473):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_set_compressed_message(input_rpc input_compressed_message input_compressed_message_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1787)

  Source: [mcd-rpc.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-239) · [LMX adapter: db.lm2:2463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2463) · [mcd-rpc.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-243) · [LMX adapter: db.lm2:2463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2463)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6307eddbd24914f0).

  <a id="reading-method-capi_6307eddbd24914f0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L2859)

  Set the OP_COMPRESSED compressorId field.

  **Call shape [`mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L2859):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_set_compressor_id(input_rpc input_compressor_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1778)

  Source: [mcd-rpc.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-233) · [LMX adapter: db.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2851) · [mcd-rpc.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-237) · [LMX adapter: db.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2851)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac7c282ae40d5bc1).

  <a id="reading-method-capi_ac7c282ae40d5bc1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L2626)

  Set the OP_COMPRESSED originalOpcode field.

  **Call shape [`mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L2626):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_set_original_opcode(input_rpc input_original_opcode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1760)

  Source: [mcd-rpc.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-221) · [LMX adapter: db.lm2:2617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2617) · [mcd-rpc.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-225) · [LMX adapter: db.lm2:2617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6c800eefc3d8486).

  <a id="reading-method-capi_a6c800eefc3d8486"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L2686)

  Set the OP_COMPRESSED uncompressedSize field.

  **Call shape [`mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L2686):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_compressed_set_uncompressed_size(input_rpc input_uncompressed_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1769)

  Source: [mcd-rpc.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-227) · [LMX adapter: db.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2678) · [mcd-rpc.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-231) · [LMX adapter: db.lm2:2678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2678)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c8bc8debbf707be).

  <a id="reading-method-capi_8c8bc8debbf707be"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8658)

  Get the OP_DELETE flags field.

  **Call shape [`mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8658):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_delete_get_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2420)

  Source: [mcd-rpc.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-685) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-689) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fdd9c3fe25bfad07).

  <a id="reading-method-capi_fdd9c3fe25bfad07"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/db.lm2#L8576)

  Get the OP_DELETE selector field.

  **Call shape [`mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/db.lm2#L8576):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_delete_get_selector(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2428)

  Source: [mcd-rpc.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-691) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564) · [mcd-rpc.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-695) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5e6727df1217596).

  <a id="reading-method-capi_f5e6727df1217596"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2525)

  Set the OP_DELETE flags field.

  **Call shape [`mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2525):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_delete_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2451)

  Source: [mcd-rpc.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-703) · [LMX adapter: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2517) · [mcd-rpc.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-707) · [LMX adapter: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2517)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eeabcaad3fada0e8).

  <a id="reading-method-capi_eeabcaad3fada0e8"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2439)

  Set the OP_DELETE selector field.

  **Call shape [`mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2439):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_delete_set_selector(input_rpc input_selector)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2460)

  Source: [mcd-rpc.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-709) · [LMX adapter: db.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2431) · [mcd-rpc.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-713) · [LMX adapter: db.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2431)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e8af4fafe6b3ea9d).

  <a id="reading-method-capi_e8af4fafe6b3ea9d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L8664)

  Get the OP_GET_MORE numberToReturn field.

  **Call shape [`mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L8664):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_get_more_get_number_to_return(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_GET_MORE.

  </details>

  **C implementation:** [mcd-rpc.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2362)

  Source: [mcd-rpc.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-648) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-652) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d0c6b98f3bd60a10).

  <a id="reading-method-capi_d0c6b98f3bd60a10"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2582)

  Set the OP_GET_MORE numberToReturn field.

  **Call shape [`mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2582):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_get_more_set_number_to_return(input_rpc input_number_to_return)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_GET_MORE.

  </details>

  **C implementation:** [mcd-rpc.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2393)

  Source: [mcd-rpc.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-666) · [LMX adapter: db.lm2:2574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2574) · [mcd-rpc.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-670) · [LMX adapter: db.lm2:2574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2574)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_193c275ade91b400).

  <a id="reading-method-capi_193c275ade91b400"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/db.lm2#L8582)

  Get a pointer to the beginning of the OP_INSERT documents array.

  **Call shape [`mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/db.lm2#L8582):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_insert_get_documents(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2191)

  Source: [mcd-rpc.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-530) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564) · [mcd-rpc.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-534) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc28d2abc1e4609c).

  <a id="reading-method-capi_fc28d2abc1e4609c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L8750)

  Get the length of the OP_INSERT documents array.

  **Call shape [`mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L8750):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_insert_get_documents_len(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the length is the number of bytes, NOT the number of documents.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2199)

  Source: [mcd-rpc.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-536) · [LMX adapter: db.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8738) · [mcd-rpc.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-542) · [LMX adapter: db.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8d6a4ef4c18438a1).

  <a id="reading-method-capi_8d6a4ef4c18438a1"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8670)

  Get the OP_INSERT flags field.

  **Call shape [`mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8670):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_insert_get_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2175)

  Source: [mcd-rpc.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-518) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-522) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f02b955386543a87).

  <a id="reading-method-capi_f02b955386543a87"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2487)

  Set the OP_INSERT documents array.

  **Call shape [`mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2487):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_insert_set_documents(input_rpc input_documents input_documents_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `documents_len` MUST equal the length in bytes of the documents array.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2231)

  Source: [mcd-rpc.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-556) · [LMX adapter: db.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2477) · [mcd-rpc.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-562) · [LMX adapter: db.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2477)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd90bdfdf1f4763f).

  <a id="reading-method-capi_bd90bdfdf1f4763f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2532)

  Set the OP_INSERT flags field.

  **Call shape [`mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2532):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_insert_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2207)

  Source: [mcd-rpc.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-544) · [LMX adapter: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2517) · [mcd-rpc.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-548) · [LMX adapter: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2517)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c69c64131b6fbd4f).

  <a id="reading-method-capi_c69c64131b6fbd4f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/db.lm2#L8560)

  Get the OP_MSG checksum field.

  **Call shape [`mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/db.lm2#L8560):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_get_checksum(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `NULL` if the field is not set.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1972)

  Source: [mcd-rpc.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-369) · [LMX adapter: db.lm2:8554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8554) · [mcd-rpc.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-375) · [LMX adapter: db.lm2:8554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8554)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7356ce29d073f9cf).

  <a id="reading-method-capi_7356ce29d073f9cf"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L8772)

  Get the OP_MSG flagBits field.

  **Call shape [`mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L8772):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_get_flag_bits(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1956)

  Source: [mcd-rpc.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-357) · [LMX adapter: db.lm2:8766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8766) · [mcd-rpc.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-361) · [LMX adapter: db.lm2:8766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8766)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_46aafd756982ddba).

  <a id="reading-method-capi_46aafd756982ddba"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/db.lm2#L8756)

  Get the number of sections in the OP_MSG sections array.

  **Call shape [`mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/db.lm2#L8756):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_get_sections_count(input_rpc)
  ```

  <a id="worked-capi_45ffb66debdd6411"></a>
  **LMX example · `mcd_rpc_op_msg_get_sections_count`**

  Compare the result of `mcd_rpc_op_msg_get_sections_count` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t db.document\mongo_c_driver\mcd_rpc_op_msg_get_sections_count(rpc)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1964)

  Source: [mcd-rpc.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-363) · [LMX adapter: db.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8738) · [mcd-rpc.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-367) · [LMX adapter: db.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45ffb66debdd6411).

  <a id="reading-method-capi_45ffb66debdd6411"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/db.lm2#L1590)

  Get a pointer to the beginning of the single BSON object of the OP_MSG body section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/db.lm2#L1590):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_get_body(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 0.

  </details>

  **C implementation:** [mcd-rpc.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1845)

  Source: [mcd-rpc.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-274) · [LMX adapter: db.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1582) · [mcd-rpc.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-281) · [LMX adapter: db.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1582)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab9df2accc42a0e3).

  <a id="reading-method-capi_ab9df2accc42a0e3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L1598)

  Get a pointer to the beginning of the document sequence of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L1598):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_get_document_sequence(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1857)

  Source: [mcd-rpc.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-283) · [LMX adapter: db.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1582) · [mcd-rpc.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-290) · [LMX adapter: db.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1582)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0c245fe2bbc40d05).

  <a id="reading-method-capi_0c245fe2bbc40d05"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/db.lm2#L1622)

  Get the length of the document sequence of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/db.lm2#L1622):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_get_document_sequence_length(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the length is the number of bytes, NOT the number of documents.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1869)

  Source: [mcd-rpc.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-292) · [LMX adapter: db.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1614) · [mcd-rpc.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-301) · [LMX adapter: db.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1614)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6ad89c881658dad).

  <a id="reading-method-capi_f6ad89c881658dad"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/db.lm2#L1578)

  Get the document sequence identifier of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/db.lm2#L1578):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_get_identifier(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1833)

  Source: [mcd-rpc.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-265) · [LMX adapter: db.lm2:1570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1570) · [mcd-rpc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-272) · [LMX adapter: db.lm2:1570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1570)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9e7025ec7e151e73).

  <a id="reading-method-capi_9e7025ec7e151e73"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/db.lm2#L1634)

  Get the kind byte for the OP_MSG section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/db.lm2#L1634):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_get_kind(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.

  </details>

  **C implementation:** [mcd-rpc.c:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1801)

  Source: [mcd-rpc.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-248) · [LMX adapter: db.lm2:1626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1626) · [mcd-rpc.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-253) · [LMX adapter: db.lm2:1626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1626)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_df246187cc8a0e9f).

  <a id="reading-method-capi_df246187cc8a0e9f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/db.lm2#L1610)

  Get the length of the OP_MSG section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/db.lm2#L1610):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_get_length(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the section kind is 0, returns the length of the single BSON object.
  If the section kind is 1, returns the total length of the section.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.

  </details>

  **C implementation:** [mcd-rpc.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1810)

  Source: [mcd-rpc.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-255) · [LMX adapter: db.lm2:1602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1602) · [mcd-rpc.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-263) · [LMX adapter: db.lm2:1602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1602)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b5d4644142f8f2b5).

  <a id="reading-method-capi_b5d4644142f8f2b5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/db.lm2#L2774)

  Set the BSON object for the OP_MSG body section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/db.lm2#L2774):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_set_body(input_rpc input_index input_body)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the section length of an OP_MSG body section is equal to the length
  of the single BSON object, thus does not require a separate setter.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 0.

  </details>

  **C implementation:** [mcd-rpc.c:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1919)

  Source: [mcd-rpc.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-330) · [LMX adapter: db.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2764) · [mcd-rpc.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-339) · [LMX adapter: db.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2764)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_36b596fc2d4c0738).

  <a id="reading-method-capi_36b596fc2d4c0738"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L2791)

  Set the document sequence for the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L2791):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_set_document_sequence(input_rpc input_index input_document_sequence input_document_sequence_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `document_sequence_length` MUST equal the length in bytes of the document
  sequence.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1935)

  Source: [mcd-rpc.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-341) · [LMX adapter: db.lm2:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2779) · [mcd-rpc.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-351) · [LMX adapter: db.lm2:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2779)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15ad42c5f81826a5).

  <a id="reading-method-capi_15ad42c5f81826a5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/db.lm2#L2759)

  Set the document sequence identifier of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/db.lm2#L2759):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_set_identifier(input_rpc input_index input_identifier)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1902)

  Source: [mcd-rpc.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-321) · [LMX adapter: db.lm2:2749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2749) · [mcd-rpc.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-328) · [LMX adapter: db.lm2:2749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2749)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_93e59fd8fbe0fb78).

  <a id="reading-method-capi_93e59fd8fbe0fb78"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/db.lm2#L2821)

  Set the kind byte for the OP_MSG section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/db.lm2#L2821):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_set_kind(input_rpc input_index input_kind)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.

  </details>

  **C implementation:** [mcd-rpc.c:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1881)

  Source: [mcd-rpc.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-303) · [LMX adapter: db.lm2:2811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2811) · [mcd-rpc.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-308) · [LMX adapter: db.lm2:2811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2811)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c94e609ab60334b3).

  <a id="reading-method-capi_c94e609ab60334b3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/db.lm2#L2806)

  Set the length of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/db.lm2#L2806):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_section_set_length(input_rpc input_index input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the section length of an OP_MSG body section is equal to the length
  of the single BSON object, thus does not require a separate setter.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1891)

  Source: [mcd-rpc.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-310) · [LMX adapter: db.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2796) · [mcd-rpc.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-319) · [LMX adapter: db.lm2:2796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2796)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_491073dd0c358ae3).

  <a id="reading-method-capi_491073dd0c358ae3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/db.lm2#L2834)

  Set the OP_MSG checksum field.

  **Call shape [`mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/db.lm2#L2834):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_set_checksum(input_rpc input_checksum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1999)

  Source: [mcd-rpc.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-389) · [LMX adapter: db.lm2:2826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2826) · [mcd-rpc.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-393) · [LMX adapter: db.lm2:2826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2826)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_303cfd512de544a7).

  <a id="reading-method-capi_303cfd512de544a7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L2846)

  Set the OP_MSG flagBits field.

  **Call shape [`mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L2846):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_set_flag_bits(input_rpc input_flag_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1980)

  Source: [mcd-rpc.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-377) · [LMX adapter: db.lm2:2838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2838) · [mcd-rpc.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-381) · [LMX adapter: db.lm2:2838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2838)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4d2809e7294c99d6).

  <a id="reading-method-capi_4d2809e7294c99d6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/db.lm2#L2744)

  Set the number of sections in the OP_MSG section array.

  **Call shape [`mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/db.lm2#L2744):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_msg_set_sections_count(input_rpc input_section_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1989)

  Source: [mcd-rpc.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-383) · [LMX adapter: db.lm2:2737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2737) · [mcd-rpc.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-387) · [LMX adapter: db.lm2:2737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2737)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f77f604e78b45c7d).

  <a id="reading-method-capi_f77f604e78b45c7d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/db.lm2#L8600)

  Get a pointer to the beginning of the OP_REPLY documents array.

  **Call shape [`mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/db.lm2#L8600):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_get_documents(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `NULL` if the OP_REPLY numberReturned field equals 0.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2042)

  Source: [mcd-rpc.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-420) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564) · [mcd-rpc.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-426) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_509a57a35bc6f932).

  <a id="reading-method-capi_509a57a35bc6f932"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L8762)

  Get the length of the OP_REPLY documents array.

  **Call shape [`mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L8762):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_get_documents_len(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the length is the number of bytes, NOT the number of documents.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2050)

  Source: [mcd-rpc.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-428) · [LMX adapter: db.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8738) · [mcd-rpc.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-434) · [LMX adapter: db.lm2:8738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b7599a0d9799cb1a).

  <a id="reading-method-capi_b7599a0d9799cb1a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/db.lm2#L8700)

  Get the OP_REPLY numberReturned field.

  **Call shape [`mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/db.lm2#L8700):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_get_number_returned(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2034)

  Source: [mcd-rpc.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-414) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-418) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ba0623de858e6c48).

  <a id="reading-method-capi_ba0623de858e6c48"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/db.lm2#L8706)

  Get the OP_REPLY responseFlags field.

  **Call shape [`mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/db.lm2#L8706):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_get_response_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2010)

  Source: [mcd-rpc.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-396) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-400) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cb2aef9e3bedbaa3).

  <a id="reading-method-capi_cb2aef9e3bedbaa3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/db.lm2#L8712)

  Get the OP_REPLY startingFrom field.

  **Call shape [`mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/db.lm2#L8712):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_get_starting_from(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2026)

  Source: [mcd-rpc.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-408) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-412) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a7ffe1799db08df0).

  <a id="reading-method-capi_a7ffe1799db08df0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2495)

  Set the OP_REPLY documents field.

  **Call shape [`mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2495):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_set_documents(input_rpc input_documents input_documents_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `documents_len` MUST equal the length in bytes of the documents array.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2090)

  Source: [mcd-rpc.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-460) · [LMX adapter: db.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2477) · [mcd-rpc.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-466) · [LMX adapter: db.lm2:2477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2477)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0901af67c4cc6d94).

  <a id="reading-method-capi_0901af67c4cc6d94"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/db.lm2#L2570)

  Set the OP_REPLY numberReturned field.

  **Call shape [`mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/db.lm2#L2570):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_set_number_returned(input_rpc input_number_returned)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2082)

  Source: [mcd-rpc.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-454) · [LMX adapter: db.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2562) · [mcd-rpc.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-458) · [LMX adapter: db.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2562)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6397ca7ca96cfba).

  <a id="reading-method-capi_f6397ca7ca96cfba"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/db.lm2#L2650)

  Set the OP_REPLY responseFlags field.

  **Call shape [`mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/db.lm2#L2650):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_set_response_flags(input_rpc input_response_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2058)

  Source: [mcd-rpc.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-436) · [LMX adapter: db.lm2:2642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2642) · [mcd-rpc.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-440) · [LMX adapter: db.lm2:2642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2642)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fbb33686292842de).

  <a id="reading-method-capi_fbb33686292842de"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/db.lm2#L2674)

  Set the OP_REPLY startingFrom field.

  **Call shape [`mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/db.lm2#L2674):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_set_starting_from(input_rpc input_starting_from)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2074)

  Source: [mcd-rpc.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-448) · [LMX adapter: db.lm2:2666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2666) · [mcd-rpc.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-452) · [LMX adapter: db.lm2:2666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2666)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_054b4703a6003627).

  <a id="reading-method-capi_054b4703a6003627"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8718)

  Get the OP_UPDATE flags field.

  **Call shape [`mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8718):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_update_get_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2111)

  Source: [mcd-rpc.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-475) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616) · [mcd-rpc.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-479) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c63c1ce6af420225).

  <a id="reading-method-capi_c63c1ce6af420225"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/db.lm2#L8606)

  Get the OP_UPDATE selector field.

  **Call shape [`mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/db.lm2#L8606):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_update_get_selector(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2119)

  Source: [mcd-rpc.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-481) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564) · [mcd-rpc.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-485) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_537fef85174662dd).

  <a id="reading-method-capi_537fef85174662dd"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/db.lm2#L8612)

  Get the OP_UPDATE update field.

  **Call shape [`mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/db.lm2#L8612):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_update_get_update(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2127)

  Source: [mcd-rpc.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-487) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564) · [mcd-rpc.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-491) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8564)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c0ca6d7e4694bb4c).

  <a id="reading-method-capi_c0ca6d7e4694bb4c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2546)

  Set the OP_UPDATE flags field.

  **Call shape [`mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2546):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_update_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2150)

  Source: [mcd-rpc.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-499) · [LMX adapter: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2517) · [mcd-rpc.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-503) · [LMX adapter: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2517)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_905adad63c0e71b7).

  <a id="reading-method-capi_905adad63c0e71b7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2446)

  Set the OP_UPDATE selector field.

  **Call shape [`mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2446):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_update_set_selector(input_rpc input_selector)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2158)

  Source: [mcd-rpc.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-505) · [LMX adapter: db.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2431) · [mcd-rpc.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-509) · [LMX adapter: db.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2431)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc03a319a7940979).

  <a id="reading-method-capi_fc03a319a7940979"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/db.lm2#L2458)

  Set the OP_UPDATE update field.

  **Call shape [`mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/db.lm2#L2458):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_update_set_update(input_rpc input_update)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2166)

  Source: [mcd-rpc.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-511) · [LMX adapter: db.lm2:2450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2450) · [mcd-rpc.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-515) · [LMX adapter: db.lm2:2450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2450)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ba5445b5c846da3f).

  <a id="reading-method-capi_ba5445b5c846da3f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Sockets and addresses

| Arguments | Meaning and use |
| --- | --- |
| `client`, `stream` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `sock`, `addr`, `addrlen`, `socket`, `domain`, `type`, `protocol`, `backlog` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `expire_at`, `buf`, `buflen`, `iov`, `iovcnt`, `timeoutms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

- [`db.document\mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/db.lm2#L5051)

  **Call shape [`mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/db.lm2#L5051):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_sockettimeoutms(input_client input_timeoutms)
  ```

  **C implementation:** [mongoc-client.c:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1231)

  Source: [mongoc-client.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-115) · [LMX adapter: db.lm2:5044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5044) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5044)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_256da4c7fa4f0bed).

  <a id="reading-method-capi_256da4c7fa4f0bed"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_accept`](../../docs/core_catalog/bindings/db.lm2#L7160)

  **Call shape [`mongoc_socket_accept`](../../docs/core_catalog/bindings/db.lm2#L7160):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_accept(input_sock input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-628)

  Source: [mongoc-socket.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-63) · [LMX adapter: db.lm2:7152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7152)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14ef4ae79714c700).

  <a id="reading-method-capi_14ef4ae79714c700"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_bind`](../../docs/core_catalog/bindings/db.lm2#L7210)

  **Call shape [`mongoc_socket_bind`](../../docs/core_catalog/bindings/db.lm2#L7210):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_bind(input_sock input_addr input_addrlen)
  ```

  **C implementation:** [mongoc-socket.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-738)

  Source: [mongoc-socket.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-65) · [LMX adapter: db.lm2:7201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7201)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_373a5604f9fdd8bb).

  <a id="reading-method-capi_373a5604f9fdd8bb"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_check_closed`](../../docs/core_catalog/bindings/db.lm2#L11339)

  **Call shape [`mongoc_socket_check_closed`](../../docs/core_catalog/bindings/db.lm2#L11339):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_check_closed(input_sock)
  ```

  <a id="worked-capi_f1318cc6d8a1348d"></a>
  **LMX example · `mongoc_socket_check_closed`**

  Record the answer from `mongoc_socket_check_closed` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_socket_check_closed(sock)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-socket.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1478)

  Source: [mongoc-socket.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-91) · [LMX adapter: db.lm2:11334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11334)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f1318cc6d8a1348d).

  <a id="reading-method-capi_f1318cc6d8a1348d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_close`](../../docs/core_catalog/bindings/db.lm2#L11365)

  **Call shape [`mongoc_socket_close`](../../docs/core_catalog/bindings/db.lm2#L11365):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_close(input_socket)
  ```

  **C implementation:** [mongoc-socket.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-759)

  Source: [mongoc-socket.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-67) · [LMX adapter: db.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11360)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f398889238e31a09).

  <a id="reading-method-capi_f398889238e31a09"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_connect`](../../docs/core_catalog/bindings/db.lm2#L7227)

  **Call shape [`mongoc_socket_connect`](../../docs/core_catalog/bindings/db.lm2#L7227):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_connect(input_sock input_addr input_addrlen input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-821)

  Source: [mongoc-socket.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-69) · [LMX adapter: db.lm2:7215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7215)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a0da628b8187a3e0).

  <a id="reading-method-capi_a0da628b8187a3e0"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_destroy`](../../docs/core_catalog/bindings/db.lm2#L11356)

  **Call shape [`mongoc_socket_destroy`](../../docs/core_catalog/bindings/db.lm2#L11356):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_destroy(input_sock)
  ```

  **C implementation:** [mongoc-socket.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-889)

  Source: [mongoc-socket.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-73) · [LMX adapter: db.lm2:11352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11352)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_76b0c6453a0845f3).

  <a id="reading-method-capi_76b0c6453a0845f3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_errno`](../../docs/core_catalog/bindings/db.lm2#L11330)

  **Call shape [`mongoc_socket_errno`](../../docs/core_catalog/bindings/db.lm2#L11330):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_errno(input_sock)
  ```

  **C implementation:** [mongoc-socket.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-576)

  Source: [mongoc-socket.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-75) · [LMX adapter: db.lm2:11325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11325)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3a8ee6d7f888d645).

  <a id="reading-method-capi_3a8ee6d7f888d645"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/db.lm2#L11348)

  **Call shape [`mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/db.lm2#L11348):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_getnameinfo(input_sock)
  ```

  **C implementation:** [mongoc-socket.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1452)

  Source: [mongoc-socket.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-71) · [LMX adapter: db.lm2:11343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11343)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0b25d3a543f254ba).

  <a id="reading-method-capi_0b25d3a543f254ba"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_getsockname`](../../docs/core_catalog/bindings/db.lm2#L7258)

  **Call shape [`mongoc_socket_getsockname`](../../docs/core_catalog/bindings/db.lm2#L7258):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_getsockname(input_sock input_addr input_addrlen)
  ```

  **C implementation:** [mongoc-socket.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1433)

  Source: [mongoc-socket.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-77) · [LMX adapter: db.lm2:7249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec28b4a52c8c2216).

  <a id="reading-method-capi_ec28b4a52c8c2216"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/db.lm2#L7880)

  **Call shape [`mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/db.lm2#L7880):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_inet_ntop(input_rp input_buf input_buflen)
  ```

  **C implementation:** [mongoc-socket.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1520)

  Source: [mongoc-socket.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-93) · [LMX adapter: db.lm2:7872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7872) · [mongoc-socket.c:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1521)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_708cea12f2e8657c).

  <a id="reading-method-capi_708cea12f2e8657c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_listen`](../../docs/core_catalog/bindings/db.lm2#L7270)

  **Call shape [`mongoc_socket_listen`](../../docs/core_catalog/bindings/db.lm2#L7270):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_listen(input_sock input_backlog)
  ```

  **C implementation:** [mongoc-socket.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-917)

  Source: [mongoc-socket.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-79) · [LMX adapter: db.lm2:7263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7263)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8fb372e75dcc5b4).

  <a id="reading-method-capi_d8fb372e75dcc5b4"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_new`](../../docs/core_catalog/bindings/db.lm2#L1271)

  **Call shape [`mongoc_socket_new`](../../docs/core_catalog/bindings/db.lm2#L1271):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_new(input_domain input_type input_protocol)
  ```

  **C implementation:** [mongoc-socket.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-958)

  Source: [mongoc-socket.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-81) · [LMX adapter: db.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1264)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc5ac73e84445caa).

  <a id="reading-method-capi_fc5ac73e84445caa"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_poll`](../../docs/core_catalog/bindings/db.lm2#L7130)

  **Call shape [`mongoc_socket_poll`](../../docs/core_catalog/bindings/db.lm2#L7130):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_poll(input_sds input_nsds input_timeout)
  ```

  **C implementation:** [mongoc-socket.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-285)

  Source: [mongoc-socket.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-95) · [LMX adapter: db.lm2:7121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b20f3530cb438d0d).

  <a id="reading-method-capi_b20f3530cb438d0d"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_recv`](../../docs/core_catalog/bindings/db.lm2#L7196)

  **Call shape [`mongoc_socket_recv`](../../docs/core_catalog/bindings/db.lm2#L7196):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_recv(input_sock input_buf input_buflen input_flags input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1047)

  Source: [mongoc-socket.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-83) · [LMX adapter: db.lm2:7182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7182)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6bb2f853cc2f4d2).

  <a id="reading-method-capi_a6bb2f853cc2f4d2"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_send`](../../docs/core_catalog/bindings/db.lm2#L7147)

  **Call shape [`mongoc_socket_send`](../../docs/core_catalog/bindings/db.lm2#L7147):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_send(input_sock input_buf input_buflen input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1146)

  Source: [mongoc-socket.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-87) · [LMX adapter: db.lm2:7135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7135)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54f7d12408bb2999).

  <a id="reading-method-capi_54f7d12408bb2999"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_sendv`](../../docs/core_catalog/bindings/db.lm2#L7244)

  **Call shape [`mongoc_socket_sendv`](../../docs/core_catalog/bindings/db.lm2#L7244):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_sendv(input_sock input_iov input_iovcnt input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1339)

  Source: [mongoc-socket.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-89) · [LMX adapter: db.lm2:7232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7232)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_749190dce0ad60ba).

  <a id="reading-method-capi_749190dce0ad60ba"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7177)

  **Call shape [`mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7177):**

  ```lm2
  db.document\mongo_c_driver\mongoc_socket_setsockopt(input_sock input_level input_optname input_optval input_optlen)
  ```

  **C implementation:** [mongoc-socket.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1105)

  Source: [mongoc-socket.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-85) · [LMX adapter: db.lm2:7165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7165)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d852689b28afac91).

  <a id="reading-method-capi_d852689b28afac91"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/db.lm2#L11394)

  **Call shape [`mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/db.lm2#L11394):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_socket_get_socket(input_stream)
  ```

  **C implementation:** [mongoc-stream-socket.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.c&lang=en#line-246)

  Source: [mongoc-stream-socket.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.h&lang=en#line-36) · [LMX adapter: db.lm2:11389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11389)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_beb268dd898aabae).

  <a id="reading-method-capi_beb268dd898aabae"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_socket_new`](../../docs/core_catalog/bindings/db.lm2#L11374)

  **Call shape [`mongoc_stream_socket_new`](../../docs/core_catalog/bindings/db.lm2#L11374):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_socket_new(input_socket)
  ```

  **C implementation:** [mongoc-stream-socket.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.c&lang=en#line-317)

  Source: [mongoc-stream-socket.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.h&lang=en#line-34) · [LMX adapter: db.lm2:11369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11369)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_58b5b487470c1ad6).

  <a id="reading-method-capi_58b5b487470c1ad6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

### Byte streams and transfer configuration

| Arguments | Meaning and use |
| --- | --- |
| `stream`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `host`, `fd`, `path` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `timeout_msec`, `buf`, `count`, `iov`, `iovcnt`, `min_bytes`, `timeout_ms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen`, `initiator`, `user_data`, `events` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

- [`db.document\mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/db.lm2#L5342)

  **Call shape [`mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/db.lm2#L5342):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_handshake_description(input_client input_server_id input_opts input_error)
  ```

  **C implementation:** [mongoc-client.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2764)

  Source: [mongoc-client.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-277) · [LMX adapter: db.lm2:5328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5328) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5328)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_757cf63add125718).

  <a id="reading-method-capi_757cf63add125718"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/db.lm2#L5078)

  **Call shape [`mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/db.lm2#L5078):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_stream_initiator(input_client input_initiator input_user_data)
  ```

  **C implementation:** [mongoc-client.c:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2343)

  Source: [mongoc-client.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-121) · [LMX adapter: db.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5068) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5068)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f56d9c528973eacb).

  <a id="reading-method-capi_f56d9c528973eacb"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_handshake_data_append`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be90ed8e12fcbce7)

  Set some values in our global handshake struct. These values will be sent to the server as part of the initial connection handshake (hello). If this function is called more than once, or after we've connected to a mongod, then it will do nothing and return false. It will return true if it successfully sets the values.

  **Call form `mongoc_handshake_data_append`:** the extracted source declaration is unresolved

  <details>
  <summary>Details from the library documentation</summary>

  All arguments are optional.

  </details>

  **C implementation:** [mongoc-handshake.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.c&lang=en#line-892)

  Source: [mongoc-handshake.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.c&lang=en#line-882) · [mongoc-handshake.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.h&lang=en#line-32) · [LMX description: databases_mongo_c_driver.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2173)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be90ed8e12fcbce7).

  <a id="reading-method-capi_be90ed8e12fcbce7"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_buffered_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_05035cc02f2de152)

  **Call form `mongoc_stream_buffered_new`:** the extracted source declaration is unresolved

  **C implementation:** [mongoc-stream-buffered.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-buffered.c&lang=en#line-320)

  Source: [mongoc-stream-buffered.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-buffered.h&lang=en#line-32) · [LMX description: databases_mongo_c_driver.lmx:2402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2402)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_05035cc02f2de152).

  <a id="reading-method-capi_05035cc02f2de152"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_check_closed`](../../docs/core_catalog/bindings/db.lm2#L11441)

  **Call shape [`mongoc_stream_check_closed`](../../docs/core_catalog/bindings/db.lm2#L11441):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_check_closed(input_stream)
  ```

  <a id="worked-capi_45b83623a749cb91"></a>
  **LMX example · `mongoc_stream_check_closed`**

  Record the answer from `mongoc_stream_check_closed` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_stream_check_closed(stream)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-stream.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-383)

  Source: [mongoc-stream.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-81) · [LMX adapter: db.lm2:11431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11431)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45b83623a749cb91).

  <a id="reading-method-capi_45b83623a749cb91"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_close`](../../docs/core_catalog/bindings/db.lm2#L11420)

  mongoc_stream_close:

  **Result:** 0 on success, -1 on failure.

  **Call shape [`mongoc_stream_close`](../../docs/core_catalog/bindings/db.lm2#L11420):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_close(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-57)

  Source: [mongoc-stream.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-48) · [mongoc-stream.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-62) · [LMX adapter: db.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11413)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_007c555a6672ac0a).

  <a id="reading-method-capi_007c555a6672ac0a"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L11461)

  mongoc_stream_destroy:

  **Call shape [`mongoc_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L11461):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_destroy(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-108)

  Source: [mongoc-stream.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-100) · [mongoc-stream.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-64) · [LMX adapter: db.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11455)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9858a54ecd60c858).

  <a id="reading-method-capi_9858a54ecd60c858"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_failed`](../../docs/core_catalog/bindings/db.lm2#L11469)

  mongoc_stream_failed:

  **Call shape [`mongoc_stream_failed`](../../docs/core_catalog/bindings/db.lm2#L11469):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_failed(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-84)

  Source: [mongoc-stream.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-73) · [mongoc-stream.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-66) · [LMX adapter: db.lm2:11455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11455)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b1445432eb2e2514).

  <a id="reading-method-capi_b1445432eb2e2514"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/db.lm2#L11384)

  **Call shape [`mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/db.lm2#L11384):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_file_get_fd(input_stream)
  ```

  **C implementation:** [mongoc-stream-file.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=en#line-269)

  Source: [mongoc-stream-file.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=en#line-37) · [LMX adapter: db.lm2:11379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11379)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9b36b478530fd412).

  <a id="reading-method-capi_9b36b478530fd412"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_file_new`](../../docs/core_catalog/bindings/db.lm2#L1280)

  **Call shape [`mongoc_stream_file_new`](../../docs/core_catalog/bindings/db.lm2#L1280):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_file_new(input_fd)
  ```

  **C implementation:** [mongoc-stream-file.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=en#line-221)

  Source: [mongoc-stream-file.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=en#line-33) · [LMX adapter: db.lm2:1275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1275)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_315802806209df26).

  <a id="reading-method-capi_315802806209df26"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/db.lm2#L1339)

  **Call shape [`mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/db.lm2#L1339):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_file_new_for_path(input_path input_flags input_mode)
  ```

  **C implementation:** [mongoc-stream-file.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=en#line-244)

  Source: [mongoc-stream-file.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=en#line-35) · [LMX adapter: db.lm2:1331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1331)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_39b284c1c6723f47).

  <a id="reading-method-capi_39b284c1c6723f47"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_flush`](../../docs/core_catalog/bindings/db.lm2#L11427)

  mongoc_stream_flush:

  **Result:** 0 on success, -1 on failure.

  **Call shape [`mongoc_stream_flush`](../../docs/core_catalog/bindings/db.lm2#L11427):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_flush(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-133)

  Source: [mongoc-stream.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-124) · [mongoc-stream.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-68) · [LMX adapter: db.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11413)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_96ed72cf085d70a2).

  <a id="reading-method-capi_96ed72cf085d70a2"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/db.lm2#L11404)

  **Call shape [`mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/db.lm2#L11404):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_get_base_stream(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-294)

  Source: [mongoc-stream.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-58) · [LMX adapter: db.lm2:11399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11399)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81dff6b6e4744a91).

  <a id="reading-method-capi_81dff6b6e4744a91"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/db.lm2#L11409)

  **Call shape [`mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/db.lm2#L11409):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_get_tls_stream(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-319)

  Source: [mongoc-stream.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-60) · [LMX adapter: db.lm2:11399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11399)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dd208adee074b314).

  <a id="reading-method-capi_dd208adee074b314"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L7284)

  **Call shape [`mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L7284):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_poll(input_streams input_nstreams input_timeout_ms)
  ```

  **C implementation:** [mongoc-stream.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-330)

  Source: [mongoc-stream.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-96) · [LMX adapter: db.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7275) · [mongoc-stream.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-91) · [LMX adapter: db.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7275)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_638f5fb1c7eaf09b).

  <a id="reading-method-capi_638f5fb1c7eaf09b"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_read`](../../docs/core_catalog/bindings/db.lm2#L7397)

  mongoc_stream_read:

  **Result:** -1 on failure, otherwise the number of bytes read.

  **Call shape [`mongoc_stream_read`](../../docs/core_catalog/bindings/db.lm2#L7397):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_read(input_stream input_buf input_count input_min_bytes input_timeout_msec)
  ```

  **C implementation:** [mongoc-stream.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-259)

  Source: [mongoc-stream.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-243) · [mongoc-stream.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-77) · [LMX adapter: db.lm2:7381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7381)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c44f81b93fff1c36).

  <a id="reading-method-capi_c44f81b93fff1c36"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_readv`](../../docs/core_catalog/bindings/db.lm2#L7449)

  mongoc_stream_readv:

  **Result:** the number of bytes read or -1 on failure.

  **Call shape [`mongoc_stream_readv`](../../docs/core_catalog/bindings/db.lm2#L7449):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_readv(input_stream input_iov input_iovcnt input_min_bytes input_timeout_msec)
  ```

  **C implementation:** [mongoc-stream.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-222)

  Source: [mongoc-stream.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-206) · [mongoc-stream.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-74) · [LMX adapter: db.lm2:7433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7433)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c1f77bd7e501e69f).

  <a id="reading-method-capi_c1f77bd7e501e69f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7357)

  **Call shape [`mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7357):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_setsockopt(input_stream input_level input_optname input_optval input_optlen)
  ```

  **C implementation:** [mongoc-stream.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-281)

  Source: [mongoc-stream.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-79) · [LMX adapter: db.lm2:7345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7345)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fcc7826f50bd2fc3).

  <a id="reading-method-capi_fcc7826f50bd2fc3"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_should_retry`](../../docs/core_catalog/bindings/db.lm2#L11446)

  **Call shape [`mongoc_stream_should_retry`](../../docs/core_catalog/bindings/db.lm2#L11446):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_should_retry(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-410)

  Source: [mongoc-stream.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-85) · [LMX adapter: db.lm2:11431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11431)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd5edff7af94fea6).

  <a id="reading-method-capi_bd5edff7af94fea6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_timed_out`](../../docs/core_catalog/bindings/db.lm2#L11451)

  **Call shape [`mongoc_stream_timed_out`](../../docs/core_catalog/bindings/db.lm2#L11451):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_timed_out(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-399)

  Source: [mongoc-stream.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-83) · [LMX adapter: db.lm2:11431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11431)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7f7e6e7d75228f1c).

  <a id="reading-method-capi_7f7e6e7d75228f1c"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/db.lm2#L7321)

  mongoc_stream_tls_handshake:

  **Call shape [`mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/db.lm2#L7321):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_tls_handshake(input_stream input_host input_timeout_msec input_events input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Performs TLS handshake dance

  </details>

  **C implementation:** [mongoc-stream-tls.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-61)

  Source: [mongoc-stream-tls.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-55) · [mongoc-stream-tls.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=en#line-34) · [LMX adapter: db.lm2:7306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7306)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4c0f0934d894425).

  <a id="reading-method-capi_e4c0f0934d894425"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/db.lm2#L7301)

  **Call shape [`mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/db.lm2#L7301):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_tls_handshake_block(input_stream input_host input_timeout_msec input_error)
  ```

  **C implementation:** [mongoc-stream-tls.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-75)

  Source: [mongoc-stream-tls.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=en#line-38) · [LMX adapter: db.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7289) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7289)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8204866ae1e07ee).

  <a id="reading-method-capi_d8204866ae1e07ee"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/db.lm2#L7340)

  mongoc_stream_tls_new_with_hostname creates a TLS stream.

  **Call shape [`mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/db.lm2#L7340):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_tls_new_with_hostname(input_base_stream input_host input_opt input_client)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Side effect: May set opt->allow_invalid_hostname to true.

  Returns a new stream on success. Returns `NULL` on failure.

  </details>

  **C implementation:** [mongoc-stream-tls.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-141)

  Source: [mongoc-stream-tls.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-130) · [mongoc-stream-tls.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=en#line-41) · [LMX adapter: db.lm2:7326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7326)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_26ab5e748308fd26).

  <a id="reading-method-capi_26ab5e748308fd26"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_tls_openssl_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1e21fa4cfa3d9d6)

  --------------------------------------------------------------------------

  **Result:** NULL on failure, otherwise a mongoc_stream_t.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call form `mongoc_stream_tls_openssl_new`:** the extracted source declaration is unresolved

  <details>
  <summary>Details from the library documentation</summary>

  mongoc_stream_tls_openssl_new --

  Creates a new mongoc_stream_tls_openssl_t to communicate with a remote
  server using a TLS stream.

  @base_stream should be a stream that will become owned by the
  resulting tls stream. It will be used for raw I/O.

  </details>

  **C implementation:** [mongoc-stream-tls-openssl.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-openssl.c&lang=en#line-832)

  Source: [mongoc-stream-tls-openssl.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-openssl.c&lang=en#line-811) · [mongoc-stream-tls-openssl.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-openssl.h&lang=en#line-30) · [LMX description: databases_mongo_c_driver.lmx:2438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2438)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1e21fa4cfa3d9d6).

  <a id="reading-method-capi_e1e21fa4cfa3d9d6"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_tls_secure_channel_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5f856518647a711)

  **Call form `mongoc_stream_tls_secure_channel_new`:** the extracted source declaration is unresolved

  **C implementation:** [mongoc-stream-tls-secure-channel.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-channel.c&lang=en#line-1033)

  Source: [mongoc-stream-tls-secure-channel.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-channel.h&lang=en#line-33) · [LMX description: databases_mongo_c_driver.lmx:2440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2440)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5f856518647a711).

  <a id="reading-method-capi_d5f856518647a711"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_tls_secure_transport_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_164493795b1450b5)

  **Call form `mongoc_stream_tls_secure_transport_new`:** the extracted source declaration is unresolved

  **C implementation:** [mongoc-stream-tls-secure-transport.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-transport.c&lang=en#line-620)

  Source: [mongoc-stream-tls-secure-transport.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-transport.h&lang=en#line-33) · [LMX description: databases_mongo_c_driver.lmx:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2442)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_164493795b1450b5).

  <a id="reading-method-capi_164493795b1450b5"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_write`](../../docs/core_catalog/bindings/db.lm2#L7376)

  mongoc_stream_write:

  **Result:** -1 on failure, otherwise the number of bytes written.

  **Call shape [`mongoc_stream_write`](../../docs/core_catalog/bindings/db.lm2#L7376):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_write(input_stream input_buf input_count input_timeout_msec)
  ```

  **C implementation:** [mongoc-stream.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-186)

  Source: [mongoc-stream.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-174) · [mongoc-stream.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-72) · [LMX adapter: db.lm2:7362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7362)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_575286f2fe6c729f).

  <a id="reading-method-capi_575286f2fe6c729f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

- [`db.document\mongoc_stream_writev`](../../docs/core_catalog/bindings/db.lm2#L7428)

  mongoc_stream_writev:

  **Result:** the number of bytes written, or -1 upon failure.

  **Call shape [`mongoc_stream_writev`](../../docs/core_catalog/bindings/db.lm2#L7428):**

  ```lm2
  db.document\mongo_c_driver\mongoc_stream_writev(input_stream input_iov input_iovcnt input_timeout_msec)
  ```

  **C implementation:** [mongoc-stream.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-151)

  Source: [mongoc-stream.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-140) · [mongoc-stream.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-70) · [LMX adapter: db.lm2:7415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7415)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11a88e7f389e0b8f).

  <a id="reading-method-capi_11a88e7f389e0b8f"></a>

  [Explore: How document databases store and query flexible records](../read.html?doc=html/reading/document-database.en.md&lang=en)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
