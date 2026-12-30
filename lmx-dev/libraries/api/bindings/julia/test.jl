using Test
include("LMX.jl")

old = LMX.with_context() do c
    @test LMX.abi(c) == 1 && LMX.loader_check(c) == 0
    doc = LMX.read(c, "count: 0\n")
    LMX.put_long!(doc, "count", LMX.as_long(LMX.lookup(doc, "count")) + 1)
    @test strip(LMX.dumps(doc)) == "count: 1"
    LMX.put!(doc, "title", LMX.text(c, "ёж"))
    @test String(LMX.view(LMX.lookup(doc, "title"))) == "ёж"
    LMX.append!(doc, "tag", LMX.integer(c, 2))
    LMX.append!(doc, "tag", LMX.integer(c, 3))
    @test LMX.as_long(LMX.nth(doc, "tag", 1)) == 3
    @test String(LMX.view(LMX.key(doc, 1))) == "title"
    LMX.erase!(doc, 1)
    @test LMX.count(doc) == 3 && LMX.kind(doc) == LMX.STRUCT && LMX.as_double(LMX.at(doc, 1)) == 2
    a = LMX.create(c, LMX.ARRAY)
    LMX.append!(a, nothing, LMX.real(c, 2.5))
    @test LMX.as_double(LMX.at(a, 0)) == 2.5 && LMX.as_long(LMX.bool(c, true)) == 1
    b = LMX.bytes(c, UInt8[0, 255])
    data = LMX.view(b)
    LMX.release(b)
    @test data == UInt8[0, 255]
    @test_throws ArgumentError LMX.view(b)
    @test_throws LMX.LmxError LMX.lookup(doc, "missing")
    @test LMX.status(c) == 1 && LMX.as_long(LMX.lookup(LMX.diagnostic(c), "code")) == 1
    @test_throws LMX.LmxError LMX.operation(c, "missing")
    @test_throws LMX.LmxError LMX.bind(doc, "missing")
    @test_throws LMX.LmxError LMX.invoke(doc, [a])
    request = "message:\n    id: \"list-1\"\n    limit: 7200000\n    expression:\n        invoke:\n            method: \"tools/list\"\n"
    for id in ["first", "second", "third"]
        response = LMX.message_text(c, replace(request, "list-1" => id))
        @test occursin("catalogue", response) && occursin("correlation(\"$id\")", response)
    end
    return doc
end
@test_throws ArgumentError LMX.count(old)
println("PASS Julia")
