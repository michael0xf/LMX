import lmx.Lmx

fun main(args: Array<String>) {
    Lmx().use { ctx ->
        ctx.read("count: 0\n").use { doc ->
            doc.get("count").use { doc.putLong("count", it.asLong() + 1) }
            check(doc.dumps().trim() == "count: 1")
        }
        val limit = args.firstOrNull()?.let { "    limit: " + it.toLong() + "\n" } ?: ""
        val reply = ctx.messageText("message:\n    id: \"k1\"\n" + limit +
            "    expression:\n        invoke:\n            method: \"tools/list\"\n")
        check(reply.contains("k1") && reply.contains("catalogue"))
    }
    println("PASS Kotlin document and message")
}
