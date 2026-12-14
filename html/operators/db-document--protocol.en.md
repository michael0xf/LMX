# Protocol and network streams

Protocol and network streams — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L923) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-protocol"></a>
## Protocol and network streams

A wire message contains a header and fields for its opcode. Streams and sockets transport its bytes; RPC helpers inspect and populate message fields rather than executing collection queries themselves.

### Message headers

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `data`, `length`, `data_end` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `op_code`, `message_length`, `request_id`, `response_to` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

- [`db\document\mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/db.lm2#L8623)

  Get the msgHeader.messageLength field.

  **Call shape [`mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/db.lm2#L8623):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_get_message_length(input_rpc)
  ```

  <a id="worked-capi_9d335bcc48452874"></a>
  **LMX example · `mcd_rpc_header_get_message_length`**

  Compare the result of `mcd_rpc_header_get_message_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :int32_t db\document\mongo_c_driver\mcd_rpc_header_get_message_length(rpc)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [mcd-rpc.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1654)

  Source: [mcd-rpc.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-144) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-146) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9d335bcc48452874).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:146 (mongo_c_driver: mcd_rpc_header_get_message_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-146) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/db.lm2#L8629)

  Get the msgHeader.opCode field.

  **Call shape [`mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/db.lm2#L8629):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_get_op_code(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be called even if the RPC message is in an iovecs state.

  </details>

  **C implementation:** [mcd-rpc.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1675)

  Source: [mcd-rpc.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-156) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-160) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c28ffc060025f44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:160 (mongo_c_driver: mcd_rpc_header_get_op_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-160) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L8635)

  Get the msgHeader.requestId field.

  **Call shape [`mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L8635):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_get_request_id(input_rpc)
  ```

  **C implementation:** [mcd-rpc.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1661)

  Source: [mcd-rpc.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-148) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-150) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b6925fe5e7056540).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:150 (mongo_c_driver: mcd_rpc_header_get_request_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-150) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/db.lm2#L8641)

  Get the msgHeader.responseTo field.

  **Call shape [`mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/db.lm2#L8641):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_get_response_to(input_rpc)
  ```

  **C implementation:** [mcd-rpc.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1668)

  Source: [mcd-rpc.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-152) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-154) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b2dbcd58b7798553).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:154 (mongo_c_driver: mcd_rpc_header_get_response_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-154) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/db.lm2#L2559)

  Set the msgHeader.messageLength field.

  **Call shape [`mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/db.lm2#L2559):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_set_message_length(input_rpc input_message_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the length of the field as part of msgHeader.messageLength.

  </details>

  **C implementation:** [mcd-rpc.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1683)

  Source: [mcd-rpc.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-162) · [LMX adapter: db.lm2:2551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2551) · [mcd-rpc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-166) · [LMX adapter: db.lm2:2551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2551)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_74085047935bf3f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:166 (mongo_c_driver: mcd_rpc_header_set_message_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-166) · [LMX adapter: db.lm2:2551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2551)

- [`db\document\mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/db.lm2#L2614)

  Set the msgHeader.opCode field.

  **Call shape [`mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/db.lm2#L2614):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_set_op_code(input_rpc input_op_code)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the msgHeader.opCode field may be set more than once.

  Returns the length of the field as part of msgHeader.messageLength.

  </details>

  **C implementation:** [mcd-rpc.c:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1707)

  Source: [mcd-rpc.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-180) · [LMX adapter: db.lm2:2606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2606) · [mcd-rpc.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-186) · [LMX adapter: db.lm2:2606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2606)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_953e059d7c6e6d15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:186 (mongo_c_driver: mcd_rpc_header_set_op_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-186) · [LMX adapter: db.lm2:2606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2606)

- [`db\document\mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/db.lm2#L2639)

  Set the msgHeader.requestId field.

  **Call shape [`mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/db.lm2#L2639):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_set_request_id(input_rpc input_request_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the length of the field as part of msgHeader.messageLength.

  </details>

  **C implementation:** [mcd-rpc.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1691)

  Source: [mcd-rpc.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-168) · [LMX adapter: db.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2631) · [mcd-rpc.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-172) · [LMX adapter: db.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2631)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3153448baa82d22a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:172 (mongo_c_driver: mcd_rpc_header_set_request_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-172) · [LMX adapter: db.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2631)

- [`db\document\mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/db.lm2#L2663)

  Set the msgHeader.responseTo field.

  **Call shape [`mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/db.lm2#L2663):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_header_set_response_to(input_rpc input_response_to)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the length of the field as part of msgHeader.messageLength.

  </details>

  **C implementation:** [mcd-rpc.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1699)

  Source: [mcd-rpc.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-174) · [LMX adapter: db.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2655) · [mcd-rpc.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-178) · [LMX adapter: db.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2655)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c9efb365e613ea63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:178 (mongo_c_driver: mcd_rpc_header_set_response_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-178) · [LMX adapter: db.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2655)

- [`db\document\mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/db.lm2#L10642)

  Destroy the given RPC message object.

  **Call shape [`mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/db.lm2#L10642):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_destroy(input_rpc)
  ```

  **C implementation:** [mcd-rpc.c:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1625)

  Source: [mcd-rpc.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-131) · [LMX adapter: db.lm2:10637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10637) · [mcd-rpc.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-133) · [LMX adapter: db.lm2:10637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10637)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_df1f6deaee02a757).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:133 (mongo_c_driver: mcd_rpc_message_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-133) · [LMX adapter: db.lm2:10637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10637)

- [`db\document\mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/db.lm2#L1430)

  Convert the given array of bytes into an RPC message object. The RPC message object must be freed by `mcd_rpc_message_destroy`.

  **Call shape [`mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/db.lm2#L1430):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_from_data(input_data input_length input_data_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  valid input data. Useful for diagnosing failures.

  Note: the fields of the RPC message object are automatically converted from
  little endian to native endian.

  Returns the new RPC message object on success. Returns `NULL` on failure.

  </details>

  **C implementation:** [mcd-rpc.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-808)

  Source: [mcd-rpc.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-84) · [LMX adapter: db.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1419) · [mcd-rpc.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-96) · [LMX adapter: db.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1419)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8862386962221155).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:96 (mongo_c_driver: mcd_rpc_message_from_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-96) · [LMX adapter: db.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1419)

- [`db\document\mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/db.lm2#L2513)

  The in-place version of `mcd_rpc_message_from_data`.

  **Call shape [`mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/db.lm2#L2513):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_from_data_in_place(input_rpc input_data input_length input_data_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `true` on success. Returns `false` on failure.

  </details>

  **C implementation:** [mcd-rpc.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-831)

  Source: [mcd-rpc.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-98) · [LMX adapter: db.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2501) · [mcd-rpc.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-104) · [LMX adapter: db.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2501)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5de83f5890a6eb80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:104 (mongo_c_driver: mcd_rpc_message_from_data_in_place)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-104) · [LMX adapter: db.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2501)

- [`db\document\mcd_rpc_message_new`](../../docs/core_catalog/bindings/db.lm2#L8148)

  Return an RPC message object in an initialized state whose fields will be set manually. The return value must be freed by `mcd_rpc_message_destroy`.

  **Call shape [`mcd_rpc_message_new`](../../docs/core_catalog/bindings/db.lm2#L8148):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_new()
  ```

  **C implementation:** [mcd-rpc.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1544)

  Source: [mcd-rpc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-126) · [LMX adapter: db.lm2:8141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8141) · [mcd-rpc.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-129) · [LMX adapter: db.lm2:8141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8141)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6524081d4ae553a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:129 (mongo_c_driver: mcd_rpc_message_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-129) · [LMX adapter: db.lm2:8141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8141)

- [`db\document\mcd_rpc_message_reset`](../../docs/core_catalog/bindings/db.lm2#L10648)

  Restore the given RPC message object to an initialized state.

  **Call shape [`mcd_rpc_message_reset`](../../docs/core_catalog/bindings/db.lm2#L10648):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_reset(input_rpc)
  ```

  **C implementation:** [mcd-rpc.c:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1637)

  Source: [mcd-rpc.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-135) · [LMX adapter: db.lm2:10637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10637) · [mcd-rpc.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-137) · [LMX adapter: db.lm2:10637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10637)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a5dc86266cdb730).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:137 (mongo_c_driver: mcd_rpc_message_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-137) · [LMX adapter: db.lm2:10637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-10637)

- [`db\document\mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/db.lm2#L2699)

  Set the message length for the given RPC message object. Expected to be used in conjunction with the return values of setters.

  **Call shape [`mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/db.lm2#L2699):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_set_length(input_rpc input_value)
  ```

  **C implementation:** [mcd-rpc.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1647)

  Source: [mcd-rpc.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-139) · [LMX adapter: db.lm2:2691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2691) · [mcd-rpc.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-142) · [LMX adapter: db.lm2:2691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2691)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ba7b666dc1612ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:142 (mongo_c_driver: mcd_rpc_message_set_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-142) · [LMX adapter: db.lm2:2691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2691)

- [`db\document\mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/db.lm2#L2733)

  Convert the given RPC message object into an array of iovec structures, putting the RPC message object in an iovecs state. The return value must be freed by `bson_free`.

  **Call shape [`mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/db.lm2#L2733):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_message_to_iovecs(input_rpc input_count)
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

  Source: [mcd-rpc.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-106) · [LMX adapter: db.lm2:2724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2724) · [mcd-rpc.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-124) · [LMX adapter: db.lm2:2724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2724)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a49cfd854724cad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:124 (mongo_c_driver: mcd_rpc_message_to_iovecs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-124) · [LMX adapter: db.lm2:2724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2724)

### Protocol-operation fields

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `documents`, `documents_len`, `length`, `body`, `document_sequence`, `document_sequence_length`, `compressed_message`, `compressed_message_length` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `index`, `flags`, `flag_bits`, `kind`, `section_count`, `number_returned`, `starting_from`, `checksum` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

- [`db\document\mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L8571)

  Get the OP_COMPRESSED compressedMessage field.

  **Call shape [`mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L8571):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_compressed_message(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1744)

  Source: [mcd-rpc.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-209) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565) · [mcd-rpc.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-213) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8567c6972d2e0ad0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:213 (mongo_c_driver: mcd_rpc_op_compressed_get_compressed_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-213) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

- [`db\document\mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/db.lm2#L8745)

  Get the length of the OP_COMPRESSED compressedMessage field.

  **Call shape [`mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/db.lm2#L8745):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_compressed_message_length(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1752)

  Source: [mcd-rpc.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-215) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739) · [mcd-rpc.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-219) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a5025e5a724541a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:219 (mongo_c_driver: mcd_rpc_op_compressed_get_compressed_message_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-219) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739)

- [`db\document\mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L8783)

  Get the OP_COMPRESSED compressorId field.

  **Call shape [`mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L8783):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_compressor_id(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1736)

  Source: [mcd-rpc.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-203) · [LMX adapter: db.lm2:8777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8777) · [mcd-rpc.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-207) · [LMX adapter: db.lm2:8777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8777)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6e2127204b6c1eb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:207 (mongo_c_driver: mcd_rpc_op_compressed_get_compressor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-207) · [LMX adapter: db.lm2:8777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8777)

- [`db\document\mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L8647)

  Get the OP_COMPRESSED originalOpcode field.

  **Call shape [`mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L8647):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_original_opcode(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  This function may be called even if the RPC message is in an iovecs state.

  </details>

  **C implementation:** [mcd-rpc.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1719)

  Source: [mcd-rpc.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-189) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-195) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eb0c3aa4bf82b688).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:195 (mongo_c_driver: mcd_rpc_op_compressed_get_original_opcode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-195) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L8653)

  Get the OP_COMPRESSED uncompressedSize field.

  **Call shape [`mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L8653):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_get_uncompressed_size(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1728)

  Source: [mcd-rpc.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-197) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-201) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7bc1c0f8d9d9ec77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:201 (mongo_c_driver: mcd_rpc_op_compressed_get_uncompressed_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-201) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L2474)

  Set the OP_COMPRESSED compressedMessage field.

  **Call shape [`mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L2474):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_set_compressed_message(input_rpc input_compressed_message input_compressed_message_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1787)

  Source: [mcd-rpc.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-239) · [LMX adapter: db.lm2:2464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2464) · [mcd-rpc.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-243) · [LMX adapter: db.lm2:2464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2464)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6307eddbd24914f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:243 (mongo_c_driver: mcd_rpc_op_compressed_set_compressed_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-243) · [LMX adapter: db.lm2:2464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2464)

- [`db\document\mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L2860)

  Set the OP_COMPRESSED compressorId field.

  **Call shape [`mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L2860):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_set_compressor_id(input_rpc input_compressor_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1778)

  Source: [mcd-rpc.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-233) · [LMX adapter: db.lm2:2852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2852) · [mcd-rpc.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-237) · [LMX adapter: db.lm2:2852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2852)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac7c282ae40d5bc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:237 (mongo_c_driver: mcd_rpc_op_compressed_set_compressor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-237) · [LMX adapter: db.lm2:2852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2852)

- [`db\document\mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L2627)

  Set the OP_COMPRESSED originalOpcode field.

  **Call shape [`mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L2627):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_set_original_opcode(input_rpc input_original_opcode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1760)

  Source: [mcd-rpc.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-221) · [LMX adapter: db.lm2:2618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2618) · [mcd-rpc.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-225) · [LMX adapter: db.lm2:2618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2618)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6c800eefc3d8486).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:225 (mongo_c_driver: mcd_rpc_op_compressed_set_original_opcode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-225) · [LMX adapter: db.lm2:2618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2618)

- [`db\document\mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L2687)

  Set the OP_COMPRESSED uncompressedSize field.

  **Call shape [`mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L2687):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_compressed_set_uncompressed_size(input_rpc input_uncompressed_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_COMPRESSED.

  </details>

  **C implementation:** [mcd-rpc.c:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1769)

  Source: [mcd-rpc.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-227) · [LMX adapter: db.lm2:2679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2679) · [mcd-rpc.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-231) · [LMX adapter: db.lm2:2679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2679)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c8bc8debbf707be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:231 (mongo_c_driver: mcd_rpc_op_compressed_set_uncompressed_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-231) · [LMX adapter: db.lm2:2679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2679)

- [`db\document\mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8659)

  Get the OP_DELETE flags field.

  **Call shape [`mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8659):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_get_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2420)

  Source: [mcd-rpc.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-685) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-689) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fdd9c3fe25bfad07).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:689 (mongo_c_driver: mcd_rpc_op_delete_get_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-689) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/db.lm2#L8577)

  Get the OP_DELETE selector field.

  **Call shape [`mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/db.lm2#L8577):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_get_selector(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2428)

  Source: [mcd-rpc.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-691) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565) · [mcd-rpc.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-695) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f5e6727df1217596).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:695 (mongo_c_driver: mcd_rpc_op_delete_get_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-695) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

- [`db\document\mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2526)

  Set the OP_DELETE flags field.

  **Call shape [`mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2526):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2451)

  Source: [mcd-rpc.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-703) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518) · [mcd-rpc.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-707) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eeabcaad3fada0e8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:707 (mongo_c_driver: mcd_rpc_op_delete_set_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-707) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518)

- [`db\document\mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2440)

  Set the OP_DELETE selector field.

  **Call shape [`mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2440):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_set_selector(input_rpc input_selector)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_DELETE.

  </details>

  **C implementation:** [mcd-rpc.c:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2460)

  Source: [mcd-rpc.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-709) · [LMX adapter: db.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2432) · [mcd-rpc.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-713) · [LMX adapter: db.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e8af4fafe6b3ea9d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:713 (mongo_c_driver: mcd_rpc_op_delete_set_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-713) · [LMX adapter: db.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2432)

- [`db\document\mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L8665)

  Get the OP_GET_MORE numberToReturn field.

  **Call shape [`mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L8665):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_get_number_to_return(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_GET_MORE.

  </details>

  **C implementation:** [mcd-rpc.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2362)

  Source: [mcd-rpc.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-648) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-652) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d0c6b98f3bd60a10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:652 (mongo_c_driver: mcd_rpc_op_get_more_get_number_to_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-652) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2583)

  Set the OP_GET_MORE numberToReturn field.

  **Call shape [`mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2583):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_set_number_to_return(input_rpc input_number_to_return)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_GET_MORE.

  </details>

  **C implementation:** [mcd-rpc.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2393)

  Source: [mcd-rpc.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-666) · [LMX adapter: db.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2575) · [mcd-rpc.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-670) · [LMX adapter: db.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2575)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_193c275ade91b400).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:670 (mongo_c_driver: mcd_rpc_op_get_more_set_number_to_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-670) · [LMX adapter: db.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2575)

- [`db\document\mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/db.lm2#L8583)

  Get a pointer to the beginning of the OP_INSERT documents array.

  **Call shape [`mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/db.lm2#L8583):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_documents(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2191)

  Source: [mcd-rpc.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-530) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565) · [mcd-rpc.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-534) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc28d2abc1e4609c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:534 (mongo_c_driver: mcd_rpc_op_insert_get_documents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-534) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

- [`db\document\mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L8751)

  Get the length of the OP_INSERT documents array.

  **Call shape [`mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L8751):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_documents_len(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the length is the number of bytes, NOT the number of documents.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2199)

  Source: [mcd-rpc.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-536) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739) · [mcd-rpc.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-542) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8d6a4ef4c18438a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:542 (mongo_c_driver: mcd_rpc_op_insert_get_documents_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-542) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739)

- [`db\document\mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8671)

  Get the OP_INSERT flags field.

  **Call shape [`mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8671):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2175)

  Source: [mcd-rpc.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-518) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-522) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f02b955386543a87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:522 (mongo_c_driver: mcd_rpc_op_insert_get_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-522) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2488)

  Set the OP_INSERT documents array.

  **Call shape [`mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2488):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_set_documents(input_rpc input_documents input_documents_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `documents_len` MUST equal the length in bytes of the documents array.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2231)

  Source: [mcd-rpc.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-556) · [LMX adapter: db.lm2:2478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2478) · [mcd-rpc.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-562) · [LMX adapter: db.lm2:2478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2478)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd90bdfdf1f4763f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:562 (mongo_c_driver: mcd_rpc_op_insert_set_documents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-562) · [LMX adapter: db.lm2:2478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2478)

- [`db\document\mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2533)

  Set the OP_INSERT flags field.

  **Call shape [`mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2533):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_INSERT.

  </details>

  **C implementation:** [mcd-rpc.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2207)

  Source: [mcd-rpc.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-544) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518) · [mcd-rpc.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-548) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c69c64131b6fbd4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:548 (mongo_c_driver: mcd_rpc_op_insert_set_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-548) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518)

- [`db\document\mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/db.lm2#L8561)

  Get the OP_MSG checksum field.

  **Call shape [`mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/db.lm2#L8561):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_get_checksum(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `NULL` if the field is not set.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1972)

  Source: [mcd-rpc.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-369) · [LMX adapter: db.lm2:8555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8555) · [mcd-rpc.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-375) · [LMX adapter: db.lm2:8555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8555)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7356ce29d073f9cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:375 (mongo_c_driver: mcd_rpc_op_msg_get_checksum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-375) · [LMX adapter: db.lm2:8555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8555)

- [`db\document\mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L8773)

  Get the OP_MSG flagBits field.

  **Call shape [`mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L8773):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_get_flag_bits(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1956)

  Source: [mcd-rpc.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-357) · [LMX adapter: db.lm2:8767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8767) · [mcd-rpc.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-361) · [LMX adapter: db.lm2:8767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8767)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_46aafd756982ddba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:361 (mongo_c_driver: mcd_rpc_op_msg_get_flag_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-361) · [LMX adapter: db.lm2:8767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8767)

- [`db\document\mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/db.lm2#L8757)

  Get the number of sections in the OP_MSG sections array.

  **Call shape [`mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/db.lm2#L8757):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_get_sections_count(input_rpc)
  ```

  <a id="worked-capi_45ffb66debdd6411"></a>
  **LMX example · `mcd_rpc_op_msg_get_sections_count`**

  Compare the result of `mcd_rpc_op_msg_get_sections_count` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t db\document\mongo_c_driver\mcd_rpc_op_msg_get_sections_count(rpc)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1964)

  Source: [mcd-rpc.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-363) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739) · [mcd-rpc.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-367) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45ffb66debdd6411).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:367 (mongo_c_driver: mcd_rpc_op_msg_get_sections_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-367) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739)

- [`db\document\mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/db.lm2#L1591)

  Get a pointer to the beginning of the single BSON object of the OP_MSG body section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/db.lm2#L1591):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_body(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 0.

  </details>

  **C implementation:** [mcd-rpc.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1845)

  Source: [mcd-rpc.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-274) · [LMX adapter: db.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1583) · [mcd-rpc.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-281) · [LMX adapter: db.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ab9df2accc42a0e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:281 (mongo_c_driver: mcd_rpc_op_msg_section_get_body)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-281) · [LMX adapter: db.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1583)

- [`db\document\mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L1599)

  Get a pointer to the beginning of the document sequence of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L1599):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_document_sequence(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1857)

  Source: [mcd-rpc.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-283) · [LMX adapter: db.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1583) · [mcd-rpc.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-290) · [LMX adapter: db.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0c245fe2bbc40d05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:290 (mongo_c_driver: mcd_rpc_op_msg_section_get_document_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-290) · [LMX adapter: db.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1583)

- [`db\document\mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/db.lm2#L1623)

  Get the length of the document sequence of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/db.lm2#L1623):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_document_sequence_length(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the length is the number of bytes, NOT the number of documents.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1869)

  Source: [mcd-rpc.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-292) · [LMX adapter: db.lm2:1615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1615) · [mcd-rpc.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-301) · [LMX adapter: db.lm2:1615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1615)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6ad89c881658dad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:301 (mongo_c_driver: mcd_rpc_op_msg_section_get_document_sequence_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-301) · [LMX adapter: db.lm2:1615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1615)

- [`db\document\mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/db.lm2#L1579)

  Get the document sequence identifier of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/db.lm2#L1579):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_identifier(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1833)

  Source: [mcd-rpc.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-265) · [LMX adapter: db.lm2:1571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1571) · [mcd-rpc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-272) · [LMX adapter: db.lm2:1571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1571)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9e7025ec7e151e73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:272 (mongo_c_driver: mcd_rpc_op_msg_section_get_identifier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-272) · [LMX adapter: db.lm2:1571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1571)

- [`db\document\mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/db.lm2#L1635)

  Get the kind byte for the OP_MSG section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/db.lm2#L1635):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_kind(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.

  </details>

  **C implementation:** [mcd-rpc.c:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1801)

  Source: [mcd-rpc.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-248) · [LMX adapter: db.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1627) · [mcd-rpc.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-253) · [LMX adapter: db.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1627)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_df246187cc8a0e9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:253 (mongo_c_driver: mcd_rpc_op_msg_section_get_kind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-253) · [LMX adapter: db.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1627)

- [`db\document\mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/db.lm2#L1611)

  Get the length of the OP_MSG section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/db.lm2#L1611):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_get_length(input_rpc input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the section kind is 0, returns the length of the single BSON object.
  If the section kind is 1, returns the total length of the section.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.

  </details>

  **C implementation:** [mcd-rpc.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1810)

  Source: [mcd-rpc.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-255) · [LMX adapter: db.lm2:1603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1603) · [mcd-rpc.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-263) · [LMX adapter: db.lm2:1603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1603)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b5d4644142f8f2b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:263 (mongo_c_driver: mcd_rpc_op_msg_section_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-263) · [LMX adapter: db.lm2:1603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1603)

- [`db\document\mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/db.lm2#L2775)

  Set the BSON object for the OP_MSG body section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/db.lm2#L2775):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_body(input_rpc input_index input_body)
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

  Source: [mcd-rpc.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-330) · [LMX adapter: db.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2765) · [mcd-rpc.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-339) · [LMX adapter: db.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2765)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_36b596fc2d4c0738).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:339 (mongo_c_driver: mcd_rpc_op_msg_section_set_body)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-339) · [LMX adapter: db.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2765)

- [`db\document\mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L2792)

  Set the document sequence for the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L2792):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_document_sequence(input_rpc input_index input_document_sequence input_document_sequence_length)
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

  Source: [mcd-rpc.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-341) · [LMX adapter: db.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2780) · [mcd-rpc.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-351) · [LMX adapter: db.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2780)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15ad42c5f81826a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:351 (mongo_c_driver: mcd_rpc_op_msg_section_set_document_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-351) · [LMX adapter: db.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2780)

- [`db\document\mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/db.lm2#L2760)

  Set the document sequence identifier of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/db.lm2#L2760):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_identifier(input_rpc input_index input_identifier)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.
  The section kind at the given index MUST equal 1.

  </details>

  **C implementation:** [mcd-rpc.c:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1902)

  Source: [mcd-rpc.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-321) · [LMX adapter: db.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2750) · [mcd-rpc.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-328) · [LMX adapter: db.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2750)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_93e59fd8fbe0fb78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:328 (mongo_c_driver: mcd_rpc_op_msg_section_set_identifier)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-328) · [LMX adapter: db.lm2:2750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2750)

- [`db\document\mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/db.lm2#L2822)

  Set the kind byte for the OP_MSG section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/db.lm2#L2822):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_kind(input_rpc input_index input_kind)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.
  The given index MUST be a valid index into the OP_MSG sections array.

  </details>

  **C implementation:** [mcd-rpc.c:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1881)

  Source: [mcd-rpc.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-303) · [LMX adapter: db.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2812) · [mcd-rpc.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-308) · [LMX adapter: db.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2812)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c94e609ab60334b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:308 (mongo_c_driver: mcd_rpc_op_msg_section_set_kind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-308) · [LMX adapter: db.lm2:2812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2812)

- [`db\document\mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/db.lm2#L2807)

  Set the length of the OP_MSG document sequence section at the given index.

  **Call shape [`mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/db.lm2#L2807):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_section_set_length(input_rpc input_index input_length)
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

  Source: [mcd-rpc.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-310) · [LMX adapter: db.lm2:2797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2797) · [mcd-rpc.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-319) · [LMX adapter: db.lm2:2797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2797)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_491073dd0c358ae3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:319 (mongo_c_driver: mcd_rpc_op_msg_section_set_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-319) · [LMX adapter: db.lm2:2797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2797)

- [`db\document\mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/db.lm2#L2835)

  Set the OP_MSG checksum field.

  **Call shape [`mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/db.lm2#L2835):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_set_checksum(input_rpc input_checksum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1999)

  Source: [mcd-rpc.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-389) · [LMX adapter: db.lm2:2827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2827) · [mcd-rpc.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-393) · [LMX adapter: db.lm2:2827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2827)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_303cfd512de544a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:393 (mongo_c_driver: mcd_rpc_op_msg_set_checksum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-393) · [LMX adapter: db.lm2:2827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2827)

- [`db\document\mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L2847)

  Set the OP_MSG flagBits field.

  **Call shape [`mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L2847):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_set_flag_bits(input_rpc input_flag_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1980)

  Source: [mcd-rpc.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-377) · [LMX adapter: db.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2839) · [mcd-rpc.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-381) · [LMX adapter: db.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2839)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4d2809e7294c99d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:381 (mongo_c_driver: mcd_rpc_op_msg_set_flag_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-381) · [LMX adapter: db.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2839)

- [`db\document\mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/db.lm2#L2745)

  Set the number of sections in the OP_MSG section array.

  **Call shape [`mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/db.lm2#L2745):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_msg_set_sections_count(input_rpc input_section_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_MSG.

  </details>

  **C implementation:** [mcd-rpc.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-1989)

  Source: [mcd-rpc.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-383) · [LMX adapter: db.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2738) · [mcd-rpc.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-387) · [LMX adapter: db.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f77f604e78b45c7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:387 (mongo_c_driver: mcd_rpc_op_msg_set_sections_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-387) · [LMX adapter: db.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2738)

- [`db\document\mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/db.lm2#L8601)

  Get a pointer to the beginning of the OP_REPLY documents array.

  **Call shape [`mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/db.lm2#L8601):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_documents(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `NULL` if the OP_REPLY numberReturned field equals 0.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2042)

  Source: [mcd-rpc.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-420) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565) · [mcd-rpc.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-426) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_509a57a35bc6f932).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:426 (mongo_c_driver: mcd_rpc_op_reply_get_documents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-426) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

- [`db\document\mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L8763)

  Get the length of the OP_REPLY documents array.

  **Call shape [`mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L8763):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_documents_len(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: the length is the number of bytes, NOT the number of documents.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2050)

  Source: [mcd-rpc.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-428) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739) · [mcd-rpc.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-434) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b7599a0d9799cb1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:434 (mongo_c_driver: mcd_rpc_op_reply_get_documents_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-434) · [LMX adapter: db.lm2:8739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8739)

- [`db\document\mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/db.lm2#L8701)

  Get the OP_REPLY numberReturned field.

  **Call shape [`mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/db.lm2#L8701):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_number_returned(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2034)

  Source: [mcd-rpc.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-414) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-418) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ba0623de858e6c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:418 (mongo_c_driver: mcd_rpc_op_reply_get_number_returned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-418) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/db.lm2#L8707)

  Get the OP_REPLY responseFlags field.

  **Call shape [`mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/db.lm2#L8707):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_response_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2010)

  Source: [mcd-rpc.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-396) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-400) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cb2aef9e3bedbaa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:400 (mongo_c_driver: mcd_rpc_op_reply_get_response_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-400) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/db.lm2#L8713)

  Get the OP_REPLY startingFrom field.

  **Call shape [`mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/db.lm2#L8713):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_starting_from(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2026)

  Source: [mcd-rpc.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-408) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-412) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a7ffe1799db08df0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:412 (mongo_c_driver: mcd_rpc_op_reply_get_starting_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-412) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2496)

  Set the OP_REPLY documents field.

  **Call shape [`mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2496):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_documents(input_rpc input_documents input_documents_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `documents_len` MUST equal the length in bytes of the documents array.

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2090)

  Source: [mcd-rpc.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-460) · [LMX adapter: db.lm2:2478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2478) · [mcd-rpc.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-466) · [LMX adapter: db.lm2:2478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2478)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0901af67c4cc6d94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:466 (mongo_c_driver: mcd_rpc_op_reply_set_documents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-466) · [LMX adapter: db.lm2:2478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2478)

- [`db\document\mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/db.lm2#L2571)

  Set the OP_REPLY numberReturned field.

  **Call shape [`mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/db.lm2#L2571):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_number_returned(input_rpc input_number_returned)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2082)

  Source: [mcd-rpc.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-454) · [LMX adapter: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2563) · [mcd-rpc.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-458) · [LMX adapter: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2563)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6397ca7ca96cfba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:458 (mongo_c_driver: mcd_rpc_op_reply_set_number_returned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-458) · [LMX adapter: db.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2563)

- [`db\document\mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/db.lm2#L2651)

  Set the OP_REPLY responseFlags field.

  **Call shape [`mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/db.lm2#L2651):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_response_flags(input_rpc input_response_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2058)

  Source: [mcd-rpc.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-436) · [LMX adapter: db.lm2:2643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2643) · [mcd-rpc.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-440) · [LMX adapter: db.lm2:2643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2643)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fbb33686292842de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:440 (mongo_c_driver: mcd_rpc_op_reply_set_response_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-440) · [LMX adapter: db.lm2:2643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2643)

- [`db\document\mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/db.lm2#L2675)

  Set the OP_REPLY startingFrom field.

  **Call shape [`mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/db.lm2#L2675):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_starting_from(input_rpc input_starting_from)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_REPLY.

  </details>

  **C implementation:** [mcd-rpc.c:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2074)

  Source: [mcd-rpc.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-448) · [LMX adapter: db.lm2:2667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2667) · [mcd-rpc.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-452) · [LMX adapter: db.lm2:2667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2667)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_054b4703a6003627).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:452 (mongo_c_driver: mcd_rpc_op_reply_set_starting_from)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-452) · [LMX adapter: db.lm2:2667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2667)

- [`db\document\mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8719)

  Get the OP_UPDATE flags field.

  **Call shape [`mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8719):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_flags(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2111)

  Source: [mcd-rpc.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-475) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617) · [mcd-rpc.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-479) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c63c1ce6af420225).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:479 (mongo_c_driver: mcd_rpc_op_update_get_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-479) · [LMX adapter: db.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8617)

- [`db\document\mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/db.lm2#L8607)

  Get the OP_UPDATE selector field.

  **Call shape [`mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/db.lm2#L8607):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_selector(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2119)

  Source: [mcd-rpc.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-481) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565) · [mcd-rpc.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-485) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_537fef85174662dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:485 (mongo_c_driver: mcd_rpc_op_update_get_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-485) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

- [`db\document\mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/db.lm2#L8613)

  Get the OP_UPDATE update field.

  **Call shape [`mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/db.lm2#L8613):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_update(input_rpc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2127)

  Source: [mcd-rpc.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-487) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565) · [mcd-rpc.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-491) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c0ca6d7e4694bb4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:491 (mongo_c_driver: mcd_rpc_op_update_get_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-491) · [LMX adapter: db.lm2:8565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-8565)

- [`db\document\mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2547)

  Set the OP_UPDATE flags field.

  **Call shape [`mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2547):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2150)

  Source: [mcd-rpc.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-499) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518) · [mcd-rpc.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-503) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_905adad63c0e71b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:503 (mongo_c_driver: mcd_rpc_op_update_set_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-503) · [LMX adapter: db.lm2:2518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2518)

- [`db\document\mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2447)

  Set the OP_UPDATE selector field.

  **Call shape [`mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/db.lm2#L2447):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_selector(input_rpc input_selector)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2158)

  Source: [mcd-rpc.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-505) · [LMX adapter: db.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2432) · [mcd-rpc.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-509) · [LMX adapter: db.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc03a319a7940979).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:509 (mongo_c_driver: mcd_rpc_op_update_set_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-509) · [LMX adapter: db.lm2:2432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2432)

- [`db\document\mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/db.lm2#L2459)

  Set the OP_UPDATE update field.

  **Call shape [`mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/db.lm2#L2459):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_update(input_rpc input_update)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The msgHeader.opCode field MUST equal MONGOC_OP_CODE_UPDATE.

  </details>

  **C implementation:** [mcd-rpc.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=en#line-2166)

  Source: [mcd-rpc.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-511) · [LMX adapter: db.lm2:2451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2451) · [mcd-rpc.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-515) · [LMX adapter: db.lm2:2451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2451)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ba5445b5c846da3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document-oriented database](https://en.wikipedia.org/wiki/Document-oriented_database) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: mcd-rpc.h:515 (mongo_c_driver: mcd_rpc_op_update_set_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=en#line-515) · [LMX adapter: db.lm2:2451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-2451)

### Sockets and addresses

| Arguments | Meaning and use |
| --- | --- |
| `client`, `stream` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `sock`, `addr`, `addrlen`, `socket`, `domain`, `type`, `protocol`, `backlog` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `expire_at`, `buf`, `buflen`, `iov`, `iovcnt`, `timeoutms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

- [`db\document\mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/db.lm2#L5052)

  **Call shape [`mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/db.lm2#L5052):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_sockettimeoutms(input_client input_timeoutms)
  ```

  **C implementation:** [mongoc-client.c:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-1231)

  Source: [mongoc-client.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-115) · [LMX adapter: db.lm2:5045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5045) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5045)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_256da4c7fa4f0bed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_accept`](../../docs/core_catalog/bindings/db.lm2#L7161)

  **Call shape [`mongoc_socket_accept`](../../docs/core_catalog/bindings/db.lm2#L7161):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_accept(input_sock input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-628)

  Source: [mongoc-socket.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-63) · [LMX adapter: db.lm2:7153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7153)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_14ef4ae79714c700).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_bind`](../../docs/core_catalog/bindings/db.lm2#L7211)

  **Call shape [`mongoc_socket_bind`](../../docs/core_catalog/bindings/db.lm2#L7211):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_bind(input_sock input_addr input_addrlen)
  ```

  **C implementation:** [mongoc-socket.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-738)

  Source: [mongoc-socket.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-65) · [LMX adapter: db.lm2:7202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7202)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_373a5604f9fdd8bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_check_closed`](../../docs/core_catalog/bindings/db.lm2#L11340)

  **Call shape [`mongoc_socket_check_closed`](../../docs/core_catalog/bindings/db.lm2#L11340):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_check_closed(input_sock)
  ```

  <a id="worked-capi_f1318cc6d8a1348d"></a>
  **LMX example · `mongoc_socket_check_closed`**

  Record the answer from `mongoc_socket_check_closed` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db\document\mongo_c_driver\mongoc_socket_check_closed(sock)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-socket.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1478)

  Source: [mongoc-socket.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-91) · [LMX adapter: db.lm2:11335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11335)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f1318cc6d8a1348d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_close`](../../docs/core_catalog/bindings/db.lm2#L11366)

  **Call shape [`mongoc_socket_close`](../../docs/core_catalog/bindings/db.lm2#L11366):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_close(input_socket)
  ```

  **C implementation:** [mongoc-socket.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-759)

  Source: [mongoc-socket.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-67) · [LMX adapter: db.lm2:11361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11361)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f398889238e31a09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_connect`](../../docs/core_catalog/bindings/db.lm2#L7228)

  **Call shape [`mongoc_socket_connect`](../../docs/core_catalog/bindings/db.lm2#L7228):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_connect(input_sock input_addr input_addrlen input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-821)

  Source: [mongoc-socket.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-69) · [LMX adapter: db.lm2:7216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7216)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a0da628b8187a3e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_destroy`](../../docs/core_catalog/bindings/db.lm2#L11357)

  **Call shape [`mongoc_socket_destroy`](../../docs/core_catalog/bindings/db.lm2#L11357):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_destroy(input_sock)
  ```

  **C implementation:** [mongoc-socket.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-889)

  Source: [mongoc-socket.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-73) · [LMX adapter: db.lm2:11353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11353)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_76b0c6453a0845f3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_errno`](../../docs/core_catalog/bindings/db.lm2#L11331)

  **Call shape [`mongoc_socket_errno`](../../docs/core_catalog/bindings/db.lm2#L11331):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_errno(input_sock)
  ```

  **C implementation:** [mongoc-socket.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-576)

  Source: [mongoc-socket.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-75) · [LMX adapter: db.lm2:11326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11326)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3a8ee6d7f888d645).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/db.lm2#L11349)

  **Call shape [`mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/db.lm2#L11349):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_getnameinfo(input_sock)
  ```

  **C implementation:** [mongoc-socket.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1452)

  Source: [mongoc-socket.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-71) · [LMX adapter: db.lm2:11344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11344)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0b25d3a543f254ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_getsockname`](../../docs/core_catalog/bindings/db.lm2#L7259)

  **Call shape [`mongoc_socket_getsockname`](../../docs/core_catalog/bindings/db.lm2#L7259):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_getsockname(input_sock input_addr input_addrlen)
  ```

  **C implementation:** [mongoc-socket.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1433)

  Source: [mongoc-socket.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-77) · [LMX adapter: db.lm2:7250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7250)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ec28b4a52c8c2216).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/db.lm2#L7881)

  **Call shape [`mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/db.lm2#L7881):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_inet_ntop(input_rp input_buf input_buflen)
  ```

  **C implementation:** [mongoc-socket.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1520)

  Source: [mongoc-socket.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-93) · [LMX adapter: db.lm2:7873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7873) · [mongoc-socket.c:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1521)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_708cea12f2e8657c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_listen`](../../docs/core_catalog/bindings/db.lm2#L7271)

  **Call shape [`mongoc_socket_listen`](../../docs/core_catalog/bindings/db.lm2#L7271):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_listen(input_sock input_backlog)
  ```

  **C implementation:** [mongoc-socket.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-917)

  Source: [mongoc-socket.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-79) · [LMX adapter: db.lm2:7264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7264)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8fb372e75dcc5b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_new`](../../docs/core_catalog/bindings/db.lm2#L1272)

  **Call shape [`mongoc_socket_new`](../../docs/core_catalog/bindings/db.lm2#L1272):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_new(input_domain input_type input_protocol)
  ```

  **C implementation:** [mongoc-socket.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-958)

  Source: [mongoc-socket.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-81) · [LMX adapter: db.lm2:1265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1265)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc5ac73e84445caa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_poll`](../../docs/core_catalog/bindings/db.lm2#L7131)

  **Call shape [`mongoc_socket_poll`](../../docs/core_catalog/bindings/db.lm2#L7131):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_poll(input_sds input_nsds input_timeout)
  ```

  **C implementation:** [mongoc-socket.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-285)

  Source: [mongoc-socket.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-95) · [LMX adapter: db.lm2:7122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7122)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b20f3530cb438d0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_recv`](../../docs/core_catalog/bindings/db.lm2#L7197)

  **Call shape [`mongoc_socket_recv`](../../docs/core_catalog/bindings/db.lm2#L7197):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_recv(input_sock input_buf input_buflen input_flags input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1047)

  Source: [mongoc-socket.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-83) · [LMX adapter: db.lm2:7183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7183)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6bb2f853cc2f4d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_send`](../../docs/core_catalog/bindings/db.lm2#L7148)

  **Call shape [`mongoc_socket_send`](../../docs/core_catalog/bindings/db.lm2#L7148):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_send(input_sock input_buf input_buflen input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1146)

  Source: [mongoc-socket.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-87) · [LMX adapter: db.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54f7d12408bb2999).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_sendv`](../../docs/core_catalog/bindings/db.lm2#L7245)

  **Call shape [`mongoc_socket_sendv`](../../docs/core_catalog/bindings/db.lm2#L7245):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_sendv(input_sock input_iov input_iovcnt input_expire_at)
  ```

  **C implementation:** [mongoc-socket.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1339)

  Source: [mongoc-socket.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-89) · [LMX adapter: db.lm2:7233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7233)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_749190dce0ad60ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7178)

  **Call shape [`mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7178):**

  ```lm2
  db\document\mongo_c_driver\mongoc_socket_setsockopt(input_sock input_level input_optname input_optval input_optlen)
  ```

  **C implementation:** [mongoc-socket.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.c&lang=en#line-1105)

  Source: [mongoc-socket.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-socket.h&lang=en#line-85) · [LMX adapter: db.lm2:7166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7166)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d852689b28afac91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/db.lm2#L11395)

  **Call shape [`mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/db.lm2#L11395):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_socket_get_socket(input_stream)
  ```

  **C implementation:** [mongoc-stream-socket.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.c&lang=en#line-246)

  Source: [mongoc-stream-socket.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.h&lang=en#line-36) · [LMX adapter: db.lm2:11390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11390)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_beb268dd898aabae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_socket_new`](../../docs/core_catalog/bindings/db.lm2#L11375)

  **Call shape [`mongoc_stream_socket_new`](../../docs/core_catalog/bindings/db.lm2#L11375):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_socket_new(input_socket)
  ```

  **C implementation:** [mongoc-stream-socket.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.c&lang=en#line-317)

  Source: [mongoc-stream-socket.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-socket.h&lang=en#line-34) · [LMX adapter: db.lm2:11370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11370)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_58b5b487470c1ad6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Byte streams and transfer configuration

| Arguments | Meaning and use |
| --- | --- |
| `stream`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `host`, `fd`, `path` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `timeout_msec`, `buf`, `count`, `iov`, `iovcnt`, `min_bytes`, `timeout_ms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen`, `initiator`, `user_data`, `events` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

- [`db\document\mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/db.lm2#L5343)

  **Call shape [`mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/db.lm2#L5343):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_handshake_description(input_client input_server_id input_opts input_error)
  ```

  **C implementation:** [mongoc-client.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2764)

  Source: [mongoc-client.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-277) · [LMX adapter: db.lm2:5329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5329) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5329)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_757cf63add125718).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/db.lm2#L5079)

  **Call shape [`mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/db.lm2#L5079):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_stream_initiator(input_client input_initiator input_user_data)
  ```

  **C implementation:** [mongoc-client.c:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=en#line-2343)

  Source: [mongoc-client.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=en#line-121) · [LMX adapter: db.lm2:5069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5069) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=en#line-101) · [LMX adapter: db.lm2:5069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-5069)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f56d9c528973eacb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_handshake_data_append`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be90ed8e12fcbce7)

  Set some values in our global handshake struct. These values will be sent to the server as part of the initial connection handshake (hello). If this function is called more than once, or after we've connected to a mongod, then it will do nothing and return false. It will return true if it successfully sets the values.

  **Call form `mongoc_handshake_data_append`:** the extracted source declaration is unresolved

  <details>
  <summary>Details from the library documentation</summary>

  All arguments are optional.

  </details>

  **C implementation:** [mongoc-handshake.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.c&lang=en#line-892)

  Source: [mongoc-handshake.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.c&lang=en#line-882) · [mongoc-handshake.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-handshake.h&lang=en#line-32) · [LMX description: databases_mongo_c_driver.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2173)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_be90ed8e12fcbce7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_buffered_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_05035cc02f2de152)

  **Call form `mongoc_stream_buffered_new`:** the extracted source declaration is unresolved

  **C implementation:** [mongoc-stream-buffered.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-buffered.c&lang=en#line-320)

  Source: [mongoc-stream-buffered.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-buffered.h&lang=en#line-32) · [LMX description: databases_mongo_c_driver.lmx:2402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2402)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_05035cc02f2de152).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_check_closed`](../../docs/core_catalog/bindings/db.lm2#L11442)

  **Call shape [`mongoc_stream_check_closed`](../../docs/core_catalog/bindings/db.lm2#L11442):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_check_closed(input_stream)
  ```

  <a id="worked-capi_45b83623a749cb91"></a>
  **LMX example · `mongoc_stream_check_closed`**

  Record the answer from `mongoc_stream_check_closed` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool db\document\mongo_c_driver\mongoc_stream_check_closed(stream)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [mongoc-stream.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-383)

  Source: [mongoc-stream.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-81) · [LMX adapter: db.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45b83623a749cb91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_close`](../../docs/core_catalog/bindings/db.lm2#L11421)

  mongoc_stream_close:

  **Result:** 0 on success, -1 on failure.

  **Call shape [`mongoc_stream_close`](../../docs/core_catalog/bindings/db.lm2#L11421):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_close(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-57)

  Source: [mongoc-stream.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-48) · [mongoc-stream.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-62) · [LMX adapter: db.lm2:11414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_007c555a6672ac0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L11462)

  mongoc_stream_destroy:

  **Call shape [`mongoc_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L11462):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_destroy(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-108)

  Source: [mongoc-stream.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-100) · [mongoc-stream.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-64) · [LMX adapter: db.lm2:11456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11456)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9858a54ecd60c858).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_failed`](../../docs/core_catalog/bindings/db.lm2#L11470)

  mongoc_stream_failed:

  **Call shape [`mongoc_stream_failed`](../../docs/core_catalog/bindings/db.lm2#L11470):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_failed(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-84)

  Source: [mongoc-stream.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-73) · [mongoc-stream.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-66) · [LMX adapter: db.lm2:11456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11456)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b1445432eb2e2514).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/db.lm2#L11385)

  **Call shape [`mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/db.lm2#L11385):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_file_get_fd(input_stream)
  ```

  **C implementation:** [mongoc-stream-file.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=en#line-269)

  Source: [mongoc-stream-file.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=en#line-37) · [LMX adapter: db.lm2:11380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11380)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9b36b478530fd412).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_file_new`](../../docs/core_catalog/bindings/db.lm2#L1281)

  **Call shape [`mongoc_stream_file_new`](../../docs/core_catalog/bindings/db.lm2#L1281):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_file_new(input_fd)
  ```

  **C implementation:** [mongoc-stream-file.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=en#line-221)

  Source: [mongoc-stream-file.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=en#line-33) · [LMX adapter: db.lm2:1276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1276)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_315802806209df26).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/db.lm2#L1340)

  **Call shape [`mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/db.lm2#L1340):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_file_new_for_path(input_path input_flags input_mode)
  ```

  **C implementation:** [mongoc-stream-file.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.c&lang=en#line-244)

  Source: [mongoc-stream-file.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-file.h&lang=en#line-35) · [LMX adapter: db.lm2:1332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-1332)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_39b284c1c6723f47).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_flush`](../../docs/core_catalog/bindings/db.lm2#L11428)

  mongoc_stream_flush:

  **Result:** 0 on success, -1 on failure.

  **Call shape [`mongoc_stream_flush`](../../docs/core_catalog/bindings/db.lm2#L11428):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_flush(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-133)

  Source: [mongoc-stream.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-124) · [mongoc-stream.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-68) · [LMX adapter: db.lm2:11414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11414)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_96ed72cf085d70a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/db.lm2#L11405)

  **Call shape [`mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/db.lm2#L11405):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_get_base_stream(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-294)

  Source: [mongoc-stream.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-58) · [LMX adapter: db.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11400)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81dff6b6e4744a91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/db.lm2#L11410)

  **Call shape [`mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/db.lm2#L11410):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_get_tls_stream(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-319)

  Source: [mongoc-stream.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-60) · [LMX adapter: db.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11400)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dd208adee074b314).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L7285)

  **Call shape [`mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L7285):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_poll(input_streams input_nstreams input_timeout_ms)
  ```

  **C implementation:** [mongoc-stream.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-330)

  Source: [mongoc-stream.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-96) · [LMX adapter: db.lm2:7276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7276) · [mongoc-stream.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-91) · [LMX adapter: db.lm2:7276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7276)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_638f5fb1c7eaf09b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_read`](../../docs/core_catalog/bindings/db.lm2#L7398)

  mongoc_stream_read:

  **Result:** -1 on failure, otherwise the number of bytes read.

  **Call shape [`mongoc_stream_read`](../../docs/core_catalog/bindings/db.lm2#L7398):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_read(input_stream input_buf input_count input_min_bytes input_timeout_msec)
  ```

  **C implementation:** [mongoc-stream.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-259)

  Source: [mongoc-stream.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-243) · [mongoc-stream.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-77) · [LMX adapter: db.lm2:7382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7382)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c44f81b93fff1c36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_readv`](../../docs/core_catalog/bindings/db.lm2#L7450)

  mongoc_stream_readv:

  **Result:** the number of bytes read or -1 on failure.

  **Call shape [`mongoc_stream_readv`](../../docs/core_catalog/bindings/db.lm2#L7450):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_readv(input_stream input_iov input_iovcnt input_min_bytes input_timeout_msec)
  ```

  **C implementation:** [mongoc-stream.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-222)

  Source: [mongoc-stream.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-206) · [mongoc-stream.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-74) · [LMX adapter: db.lm2:7434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7434)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c1f77bd7e501e69f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7358)

  **Call shape [`mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L7358):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_setsockopt(input_stream input_level input_optname input_optval input_optlen)
  ```

  **C implementation:** [mongoc-stream.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-281)

  Source: [mongoc-stream.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-79) · [LMX adapter: db.lm2:7346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7346)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fcc7826f50bd2fc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_should_retry`](../../docs/core_catalog/bindings/db.lm2#L11447)

  **Call shape [`mongoc_stream_should_retry`](../../docs/core_catalog/bindings/db.lm2#L11447):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_should_retry(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-410)

  Source: [mongoc-stream.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-85) · [LMX adapter: db.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bd5edff7af94fea6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_timed_out`](../../docs/core_catalog/bindings/db.lm2#L11452)

  **Call shape [`mongoc_stream_timed_out`](../../docs/core_catalog/bindings/db.lm2#L11452):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_timed_out(input_stream)
  ```

  **C implementation:** [mongoc-stream.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-399)

  Source: [mongoc-stream.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-83) · [LMX adapter: db.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-11432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7f7e6e7d75228f1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/db.lm2#L7322)

  mongoc_stream_tls_handshake:

  **Call shape [`mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/db.lm2#L7322):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_tls_handshake(input_stream input_host input_timeout_msec input_events input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Performs TLS handshake dance

  </details>

  **C implementation:** [mongoc-stream-tls.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-61)

  Source: [mongoc-stream-tls.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-55) · [mongoc-stream-tls.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=en#line-34) · [LMX adapter: db.lm2:7307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7307)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4c0f0934d894425).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/db.lm2#L7302)

  **Call shape [`mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/db.lm2#L7302):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_tls_handshake_block(input_stream input_host input_timeout_msec input_error)
  ```

  **C implementation:** [mongoc-stream-tls.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-75)

  Source: [mongoc-stream-tls.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=en#line-38) · [LMX adapter: db.lm2:7290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7290) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: db.lm2:7290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7290)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8204866ae1e07ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/db.lm2#L7341)

  mongoc_stream_tls_new_with_hostname creates a TLS stream.

  **Call shape [`mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/db.lm2#L7341):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_tls_new_with_hostname(input_base_stream input_host input_opt input_client)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Side effect: May set opt->allow_invalid_hostname to true.

  Returns a new stream on success. Returns `NULL` on failure.

  </details>

  **C implementation:** [mongoc-stream-tls.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-141)

  Source: [mongoc-stream-tls.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.c&lang=en#line-130) · [mongoc-stream-tls.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls.h&lang=en#line-41) · [LMX adapter: db.lm2:7327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7327)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_26ab5e748308fd26).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_openssl_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1e21fa4cfa3d9d6)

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

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_secure_channel_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5f856518647a711)

  **Call form `mongoc_stream_tls_secure_channel_new`:** the extracted source declaration is unresolved

  **C implementation:** [mongoc-stream-tls-secure-channel.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-channel.c&lang=en#line-1033)

  Source: [mongoc-stream-tls-secure-channel.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-channel.h&lang=en#line-33) · [LMX description: databases_mongo_c_driver.lmx:2440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2440)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d5f856518647a711).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_tls_secure_transport_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_164493795b1450b5)

  **Call form `mongoc_stream_tls_secure_transport_new`:** the extracted source declaration is unresolved

  **C implementation:** [mongoc-stream-tls-secure-transport.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-transport.c&lang=en#line-620)

  Source: [mongoc-stream-tls-secure-transport.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-tls-secure-transport.h&lang=en#line-33) · [LMX description: databases_mongo_c_driver.lmx:2442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-2442)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_164493795b1450b5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_write`](../../docs/core_catalog/bindings/db.lm2#L7377)

  mongoc_stream_write:

  **Result:** -1 on failure, otherwise the number of bytes written.

  **Call shape [`mongoc_stream_write`](../../docs/core_catalog/bindings/db.lm2#L7377):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_write(input_stream input_buf input_count input_timeout_msec)
  ```

  **C implementation:** [mongoc-stream.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-186)

  Source: [mongoc-stream.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-174) · [mongoc-stream.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-72) · [LMX adapter: db.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7363)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_575286f2fe6c729f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_writev`](../../docs/core_catalog/bindings/db.lm2#L7429)

  mongoc_stream_writev:

  **Result:** the number of bytes written, or -1 upon failure.

  **Call shape [`mongoc_stream_writev`](../../docs/core_catalog/bindings/db.lm2#L7429):**

  ```lm2
  db\document\mongo_c_driver\mongoc_stream_writev(input_stream input_iov input_iovcnt input_timeout_msec)
  ```

  **C implementation:** [mongoc-stream.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-151)

  Source: [mongoc-stream.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.c&lang=en#line-140) · [mongoc-stream.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream.h&lang=en#line-70) · [LMX adapter: db.lm2:7416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-7416)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_11a88e7f389e0b8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
