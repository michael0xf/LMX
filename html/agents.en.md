# API for agents

<a id="agents"></a>
An agent can work with Commander through its [local API](commander.en.md#agents) or [MCP server over HTTP](#mcp). In [chat](chat.en.md), ask it to compare the two panels and suggest files to copy. You confirm the operation.

An application programming interface (API) lets an agent inspect a running application and carry out a user’s request. The owner decides which operations to offer. For example, the [LMX Commander keyboard reference](commander-service.en.md) lets an agent check the current selection, find another article and move the cursor to it.

## Giving the agent a task

[Start the keyboard reference](commander-service.en.md#run). The third line of output gives the interface address, for example `http://127.0.0.1:43197/mcp`. Give the agent **the full address from that line** and a task.

> Read the interface description at this address. Check which article is selected. Find the article on viewing a file in the catalogue, move the cursor to it and verify the selection. Tell me which key was selected before and which is selected now.

The application handles [HTTP requests](reading/http.en.md#reading-content) itself. A `GET` request to the supplied address returns a [description of the commands](../docs/com.mtk.map/lmx_commander/examples/endpoint.md), their arguments, sample messages and a list of available tools. That list can change between sessions.

For a model that handles only text, the chat client makes the HTTP requests. It passes the task and description to the model, sends the resulting LMX message to the application and gives the reply to the model. The model uses the reply to decide what to request next. This [exchange](LMX_semantics.en.md#edit-api-chat-cycle) continues until the task is complete or the application refuses a request.

<a id="chat"></a>
## Text API

Send each request below separately by `POST` to the same `/mcp` address. The request body contains one UTF-8 [LMX message](operators/message.en.md#base-message-operations). Set the `Content-Type` header to `application/lmx`.

The `current` command reads the cursor position. The `id` field distinguishes the request from others in this session.

```lmx
message:
    id: "read-1"
    expression:
        current:
```

Immediately after startup, the application replies as follows.

```lmx
message:
    correlation: "read-1"
    expression:
        result:
            key: "copy"
            row: "2"
```

The `correlation` field repeats the request ID. The `expression` field contains either a `result` or a `failure`. The selected article is on row 2 and has the key `copy`.

Now request the catalogue.

```lmx
message:
    id: "list-1"
    expression:
        catalogue:
```

The catalogue associates **F5** with `copy` and **F3** with `view`. To open the article on viewing a file, pass its key to `select`. The key remains valid if the rows change places.

```lmx
message:
    id: "select-1"
    expression:
        select:
            key: "view"
```

<a id="live"></a>
## Checking the result

Send `current` again, changing `read-1` to `read-2`. The response should contain `key: "view"` and `row: "1"`. This confirms the change from **F5** to **F3**. Give each new request a fresh `id`. An exact replay can retrieve the stored receipt with the earlier result.

For an independent check, request the panel graph with `GET /mcp/graph?root=panel`. The `focus` field now contains 0. Visible row numbers start at one, while graph indices start at zero.

### The live document and the databases

The build records a snapshot of the catalogue. If an article changes after startup, read the document to see its current text. Use the same host and port for all the following requests.

| Information needed | `GET` request |
| --- | --- |
| Structure of the document | `/mcp/graph` |
| Current article on viewing a file | `/mcp/graph?key=view` returns the document item and `/help/view` returns its text |
| Articles included in the build | `/mcp/catalogue` returns a SQLite database containing the `lmx_catalogue` table |
| Methods that call a particular method | `/mcp/build` returns a SQLite database with the `method` and `call` tables |

Open the downloaded database in read-only mode to run your own queries. In the program database, look up a method by `method.path`. Match its `number` against `call.callee`. Each matching record gives the caller’s method number in `call.caller`.

[Collaborative editing of a Mix document](operators/basic.en.md#wwm-api) uses a separate interface, `/wwm`, with its own address and permissions. Each participant receives a cursor in the document. The `select` command above moves the cursor of the keyboard reference itself.

<a id="mcp"></a>
## MCP tools

MCP (Model Context Protocol) lets a client discover tools and call them by name. If the agent has an MCP client, configure the provider connection supplied by the owner. The client negotiates a protocol version and requests the tool list. If it includes the catalogue tool from the keyboard reference, try this task.

> Use `tools/list` to find the `catalogue` tool. Check how it accepts a key and use `tools/call` to request the article with the key `copy`. Return its caption and text. Leave the cursor in place.

The text API offers the same operations. When the owner connects an external MCP provider, the application negotiates a session with it and includes its tools in the description. The `invoke` field of an LMX message carries a method name and parameters. Send these two requests to the original `/mcp` address.

```lmx
message:
    id: "tools-1"
    expression:
        invoke:
            method: "tools/list"
```

Read the tool list from the `result.json` string. The selected tool’s `inputSchema` specifies which arguments it accepts. The keyboard reference can look up an article by key.

```lmx
message:
    id: "call-1"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "catalogue"
                arguments:
                    key: "copy"
```

The result contains the article on **F5**. The selection remains on **F3**. See the [`mcp` package reference](operators/basic.en.md#mcp-api) for more about tool calls, background operations and receipts.

For development work, the owner can connect the [Astra provider](https://github.com/michael0xf/LMX/blob/main/tools/astra_mcp/native/README.md). The agent can then use the same address to retrieve a language rule with `get_spec_rule` and check examples in a documentation file with `check_doc_examples`.

<a id="network"></a>
## Connecting over a network

By default, the reference application listens on `127.0.0.1`. For a direct connection from another computer, specify the server’s network interface address and port at startup. For instance, with `LMX_MCP_BIND=192.168.1.20` and `LMX_MCP_PORT=8080` the client can use `http://192.168.1.20:8080/mcp` if the network allows the connection.

For network access or an external provider, set the session key in `LMX_MCP_TOKEN` and [configure the client](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/README.md). The client adds `Authorization: Bearer <key>` to every request, including the first `GET`. Keep it in the client settings. Leave it out of URLs and task descriptions. The built-in server uses unencrypted HTTP, so use a protected network for remote access.

[The LMX language](language.en.md) · [LMX Commander](commander.en.md#service) · [Building a microservice](microservice.en.md) · [All project documents](index.en.md#project-documents)
