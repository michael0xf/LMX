#!/bin/sh
# The same disposable listener serves a form, JSON-RPC and an LMX message.
set -eu
[ "$#" = 1 ] || { echo "check_actions.sh OUT" >&2; exit 2; }
LMX_MCP_CATALOGUE=$(cd "$1" && pwd)/build.sqlite
export LMX_MCP_CATALOGUE
bin=$(cd "$1/product" && pwd)/lmx
. "$(dirname "$0")/../../../../lmx-dev/libraries/service/tests/http.sh"
unset LMX_MCP_TOKEN LMX_MCP_WRITE_TOKEN
start
request 200 /health
request 403 /mcp -H 'Content-Type: application/json' -d '{}'
stop
LMX_MCP_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(24))')
LMX_MCP_WRITE_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(24))')
export LMX_MCP_TOKEN LMX_MCP_WRITE_TOKEN
start
request 201 /orders -d 'id=A17&sku=BOOK&qty=2'
python3 -B - "$base" <<'PY'
import ast
import http.client
import json
import os
import sys
from urllib.parse import urlsplit

url = urlsplit(sys.argv[1])
read, write = os.environ["LMX_MCP_TOKEN"], os.environ["LMX_MCP_WRITE_TOKEN"]


def post(key, body, media="application/json", status=200):
    conn = http.client.HTTPConnection(url.hostname, url.port, timeout=10)
    try:
        conn.request("POST", "/mcp", body, {"Content-Type": media, "Authorization": "Bearer " + key})
        response = conn.getresponse()
        data = response.read().decode()
        assert response.status == status, (response.status, data)
        return data
    finally:
        conn.close()


def rpc(key, method, params):
    envelope = dict(jsonrpc="2.0", id=1, method=method, params=params)
    reply = json.loads(post(key, json.dumps(envelope)))
    assert reply["id"] == 1 and "result" in reply, reply
    return reply["result"]


def call(key, name, args, fail=False):
    result = rpc(key, "tools/call", {"name": name, "arguments": args})
    assert result["isError"] is fail, result
    return result["structuredContent"]


post("wrong", "{}", status=403)
for key, inserts in [(read, False), (write, True)]:
    actions = {t["name"] for t in rpc(key, "tools/list", {})["tools"]}
    assert "find" in actions and ("insert" in actions) == inserts, actions
for key, expected in [(read, {"find"}), (write, {"find", "insert"})]:
    rows = call(key, "catalogue", {"query": "OrderStore.row"})["actions"]
    assert {row["name"] for row in rows} == expected and all(row["compiled"] for row in rows), rows
assert call(read, "find", {"id": "A17"}) == dict(id="A17", sku="BOOK", qty=2)
order = dict(id="B-2", sku="BOOK_2", qty=3)
call(read, "insert", order, fail=True)
for bad in ({"id": "!"}, {"sku": "wrong sku"}, {"qty": 0}, {"qty": 10000}, {"qty": 2.5}):
    call(write, "insert", {**order, **bad}, fail=True)
call(read, "find", {"id": "B-2"}, fail=True)
assert call(write, "insert", order) == order
call(write, "insert", {**order, "qty": 9}, fail=True)
text = post(read, '''message:
    id: "orders"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "find"
                arguments:
                    id: "B-2"
''', "application/lmx")
assert 'correlation: "orders"' in text and "result:" in text, text
assert json.loads(ast.literal_eval(text.split("json: ", 1)[1].strip())) == order
PY
request 200 /orders/B-2
[ "$(cat response)" = '{"id":"B-2","sku":"BOOK_2","qty":3}' ]
stop
echo 'PASS orders share one database across REST, MCP and LMX, with separate agent rights'
