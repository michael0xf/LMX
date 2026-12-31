local lmx = require("lmx")
local request = [[message:
    id: "compact"
    limit: 7200000
    expression:
        invoke:
            method: "tools/list"
]]
lmx.with_context(function(c)
    local doc = c:read("pages: 41\n")
    doc:put_long("pages", doc:get("pages"):as_long() + 1)
    local result = doc:dumps():gsub("%s+$", "")
    assert(result == "pages: 42", result)
    local ok, err = pcall(c.message_text, c, request)
    assert(not ok and type(err) == "table" and err.code == 12, "Expected LMX_UNAVAILABLE")
    print(result)
end)
