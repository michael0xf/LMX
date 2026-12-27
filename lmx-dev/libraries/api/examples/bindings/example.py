"""Client of this sample application. Use the SDK built by build.sh."""

import json
import lmx


def request(ctx, tag, name=None, expected="result"):
    source = f'''message:
    id: "{tag}"
    expression:
        invoke:
            method: "tools/{"call" if name else "list"}"
'''
    if name:
        source += f'            params:\n                name: "{name}"\n'
    with ctx.message(source) as reply, reply["message"] as packet:
        assert packet["correlation"] == tag
        with packet["expression"] as expression, expression[expected] as body:
            return json.loads(body["json"])


with lmx.Context() as context:
    names = [tool["name"] for tool in request(context, "list")["tools"]]
    print(names)
    assert set(names) == {"catalogue", "SQLite.info.libversion_number",
                          "SQLite.info.keyword_count"}
    for i, name in enumerate(names):
        if name == "catalogue":
            continue
        answer = request(context, f"read-{i}", name)
        assert answer["type"] == "int" and isinstance(answer["result"], int)
        print(name, answer["result"])
    assert request(context, "other", "SQLite.info.shutdown", "failure")["error"]
