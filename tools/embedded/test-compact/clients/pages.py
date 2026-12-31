import os

import lmx

with lmx.Context(os.environ["LMX_LIBRARY"]) as ctx:
    doc = ctx.read("pages: 41\n")
    doc["pages"] = doc["pages"] + 1
    output = doc.dumps().strip()
    if output != "pages: 42":
        raise RuntimeError(output)
    try:
        ctx.message_text('message:\n    id: "compact"\n    expression:\n'
                         '        invoke:\n            method: "tools/list"\n')
    except lmx.ModuleError as error:
        if error.code != lmx.Status.UNAVAILABLE:
            raise
    else:
        raise RuntimeError("Unexpected tools/list reply")
    print(output)
