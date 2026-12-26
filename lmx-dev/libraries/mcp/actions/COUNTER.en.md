# One counter, two clients

[Русский](COUNTER.ru.md) · [mcp package](../README.md)

An agent sets the counter to 42 through MCP. A second client reads it through
the LMX text API. Both clients talk to the same running program.

## The program

Two `add\tool` calls in the [counter module](check/counter.lm2) declare the actions.

```lm2
include: "<cJSON.h>"
include: "actions.lm2"

AppActions:
    value :int 0
    table:
        fill:
            McpActions.add\tool("get" "AppActions.action.run" "Read the counter" "" 0)
            McpActions.add\tool("set" "AppActions.action.run" "Set the counter" "value:i" 1)
    action:
        name :@char
        args :@c.cJSON
        return: @c.cJSON
        run:
            if: c.strcmp(name "set") = 0
                item :@c.cJSON c.cJSON_GetObjectItemCaseSensitive(args "value")
                AppActions\value := item\valueint
            result :@c.cJSON c.cJSON_CreateObject()
            c.cJSON_AddNumberToObject(result "value" AppActions\value)
            return: result
```

`get` takes no arguments. For `set`, `value:i` requires an integer and the
final `1` requires write access. The package validates the request and sends
the owner a message with a single-use request number. Only the owner changes
`value`. Both actions return the current number.

The [entry point](check/program.lm2) is one line, `mcp.agent\run()`.

## Run on Linux

In Bash at the repository root, set `TOOL` to the absolute path of the
[tool built from seed](../../../../seed/README.md). You will need TinyCC,
Python 3 and curl. This command builds the program and tests it with two
temporary keys.

```bash
OUT=$(mktemp -d)/counter
sh lmx-dev/libraries/mcp/actions/check.sh "$TOOL" "$OUT"
```

Start a fresh instance in the same shell. The two new keys stay in the
environment. The program prints its local URL with the port it picked.

```bash
export LMX_MCP_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(24))')
export LMX_MCP_WRITE_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(24))')
coproc APP { cd "$OUT" && exec ./product/lmx; }
read -r URL <&"${APP[0]}"
echo "$URL"
```

For an MCP client using Streamable HTTP, use that URL and the header
`Authorization: Bearer …` with the read key `LMX_MCP_TOKEN`. The client
sees `get` and `catalogue`. The write key `LMX_MCP_WRITE_TOKEN` also
enables `set`. Call `catalogue` with `query` set to `AppActions.action.run`
to find the actions for that method visible to the current client.

## Try both clients in the same shell

Send an MCP call with the write key. Expect `{"value":42}` in `structuredContent`.

```bash
curl --noproxy '*' -fsS "$URL" \
  -H "Authorization: Bearer $LMX_MCP_WRITE_TOKEN" -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"set","arguments":{"value":42}}}'
```

Read the counter with the read key at the same URL. The reply contains 42.

```bash
curl --noproxy '*' -fsS "$URL" \
  -H "Authorization: Bearer $LMX_MCP_TOKEN" -H 'Content-Type: application/lmx' --data-binary @- <<'LMX'
message:
    id: "read"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "get"
LMX
```

Run `kill "$APP_PID"` to stop the program. The next instance starts at zero.
