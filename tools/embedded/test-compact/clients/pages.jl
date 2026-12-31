include("LMX.jl")

LMX.with_context() do ctx
    doc = LMX.read(ctx, "pages: 41\n")
    LMX.put_long!(doc, "pages", LMX.as_long(LMX.lookup(doc, "pages")) + 1)
    output = strip(LMX.dumps(doc))
    output == "pages: 42" || error(output)
    try
        LMX.message_text(ctx, """
            message:
                id: "compact"
                expression:
                    invoke:
                        method: "tools/list"
            """)
        error("Unexpected tools/list reply")
    catch e
        e isa LMX.LmxError && e.code == 12 || rethrow() # LMX_UNAVAILABLE
    end
    println(output)
end
