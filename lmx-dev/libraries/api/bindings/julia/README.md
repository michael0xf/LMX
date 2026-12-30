# Julia · LMX ABI 1

Use Julia 1.10 with the standard Libdl module. Set `LMX_LIBRARY` to the
absolute path of the Embedded shared library. Run `julia test.jl` from
this directory.

~~~julia
include("LMX.jl")
LMX.with_context() do c
    doc = LMX.read(c, "count: 0\n")
    LMX.put_long!(doc, "count", 1)
    println(LMX.dumps(doc))
    println(LMX.message_text(c, """
        message:
            id: "list-1"
            limit: 7200000
            expression:
                invoke:
                    method: "tools/list"
        """))
end
~~~

Make sequential calls in one block to preserve actor state. The optional
`limit` in milliseconds can only raise the actor limit. `LMX.message_text`
copies the UTF-8 reply and releases its temporary values. Use `LMX.message`
for access to individual fields. The block releases remaining values at exit.
Call `LMX.release(v)` earlier in a loop. `LMX.view` copies a byte vector.
Positions and occurrences start at zero, following the C interface.

Use `LMX.operation`, `LMX.bind` and `LMX.invoke` for native operations and
attached methods. Pass `nothing` to omit an argument and
`LMX.create(c, LMX.NULL)` for an explicit LMX null. `LMX.loader_check` and
`LMX.loader_apply` return loader exit codes.
