import Foundation

func expect(_ ok: Bool, file: StaticString = #file, line: UInt = #line) {
  precondition(ok, "unexpected result", file: file, line: line)
}

func exercise(_ c: Context) throws {
  let doc = try c.read("count: 0\n")
  try doc.putLong("count", doc.get("count").asLong() + 1)
  try expect(doc.dump() == "count: 1")
  try doc.append("item", c.text("Привет"))
  try expect(doc.nth("item", 0).view() == Array("Привет".utf8))
  try expect(doc.at(1).kind() == .structure)
  try expect(doc.key(1).view() == Array("item".utf8))
  try doc.erase(1)
  try expect(doc.count() == 1)
  let obj = try c.new(.structure)
  try obj.put("enabled", c.boolean(true))
  try expect(c.double(1.25).asDouble() == 1.25)
  try expect(c.bytes([97, 0, 98]).view() == [97, 0, 98])
  expect((try? obj.bind("absent")) == nil)
  expect((try? obj.invoke([c.long(3)])) == nil)
  expect((try? c.call("missing", input: obj)) == nil)
  expect(c.lastError.code != 0)
  try expect(c.diagnostic().dump().contains("code"))

  let source = """
    message:
        id: "swift-1"
        limit: 7200000
        expression:
            invoke:
                method: "tools/list"

    """
  let reply = try c.request(source)
  expect(reply.contains("swift-1") && reply.contains("catalogue"))
  doc.release()
  expect((try? doc.kind()) == nil)
}

expect(Context.abi == 1)
let context = try Context()
try exercise(context)
try context.close()
expect(Loader.check() == 0)
print("Swift LMX OK")
