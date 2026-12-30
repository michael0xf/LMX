# LuaJIT · LMX ABI 1

Use LuaJIT 2.1 with its built-in FFI. Set `LMX_LIBRARY` to the absolute
path of the Embedded shared library. Run `luajit test.lua` from this directory
or include this directory in `package.path`.

~~~lua
local lmx = require("lmx")
lmx.with_context(function(c)
    local doc = c:read("count: 0\n")
    doc:put_long("count", 1)
    print(doc:dumps())
    print(c:message_text([[
message:
    id: "list-1"
    limit: 7200000
    expression:
        invoke:
            method: "tools/list"
]]))
end)
~~~

Make sequential calls in one callback to preserve actor state. The optional
`limit` in milliseconds can only raise the actor limit. `message_text`
copies the UTF-8 reply and releases its temporary values. Use `message` for
access to individual fields. The callback releases remaining values at exit.
Call `release` earlier in a loop. `view` copies a binary string. Positions
and occurrences start at zero. On 64-bit C long platforms, `as_long` returns
integer cdata to preserve precision.

Use `operation`, `bind` and `invoke` for native operations and attached
methods. Pass `nil` to omit an argument and `c:create(lmx.NULL)` for an
explicit LMX null. `loader_check` and `loader_apply` return loader exit codes.
