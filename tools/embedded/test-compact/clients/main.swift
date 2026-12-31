let context = try Context()
let doc = try context.read("pages: 41\n")
try doc.putLong("pages", doc.get("pages").asLong() + 1)
let out = try doc.dump()
doc.release()
guard out == "pages: 42" else { fatalError(out) }
do {
    _ = try context.request("message:\n    id: \"swift\"\n    expression:\n" +
        "        invoke:\n            method: \"tools/list\"\n")
    fatalError("Compact unexpectedly answered tools/list")
} catch let e as LMXError where e.code == 12 {
    // LMX_UNAVAILABLE
}
try context.close()
print(out)
